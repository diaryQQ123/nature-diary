<template>
  <view class="container">
    <view class="page-header">
      <text class="page-title">记录发现</text>
      <text class="page-subtitle">用镜头捕捉自然的美好瞬间</text>
    </view>

    <view class="upload-section">
      <view v-if="!coverImage" class="upload-area" @click="chooseImage">
        <view class="upload-icon">📷</view>
        <text class="upload-text">点击上传照片</text>
        <text class="upload-hint">记录你看到的自然之美</text>
      </view>
      <view v-else class="preview-area">
        <image class="preview-image" :src="coverImage" mode="aspectFill" @click="chooseImage" />
        <view class="change-btn" @click="chooseImage">
          <text>更换图片</text>
        </view>
      </view>
    </view>

    <view class="form-section">
      <view class="form-item">
        <text class="form-label">标题</text>
        <input class="form-input" v-model="formData.title" placeholder="给这个发现起个名字" placeholder-class="placeholder" />
      </view>

      <view class="form-item">
        <text class="form-label">分类</text>
        <view class="category-select">
          <view v-for="cat in categories" :key="cat.id"
            :class="['category-option', { active: formData.category === cat.name }]" @click="selectCategory(cat)">
            <text class="category-icon">{{ cat.icon }}</text>
            <text class="category-name">{{ cat.name }}</text>
          </view>
        </view>
      </view>

      <view class="form-item">
        <text class="form-label">描述</text>
        <textarea class="form-textarea" v-model="formData.description" placeholder="描述一下你观察到的细节..."
          placeholder-class="placeholder" :maxlength="500" />
        <text class="char-count">{{ formData.description.length }}/500</text>
      </view>

      <view class="form-item">
        <text class="form-label">位置</text>
        <view class="location-row" @click="getLocation">
          <text class="location-icon">📍</text>
          <text class="location-text">{{ addressObj.name || '点击获取位置' }}</text>
          <text class="location-arrow">›</text>
        </view>
      </view>

      <view class="form-item">
        <text class="form-label">天气</text>
        <view class="weather-select">
          <view v-for="w in weatherOptions" :key="w.icon"
            :class="['weather-option', { active: formData.weather === w.icon }]" @click="selectWeather(w)">
            <text class="weather-icon">{{ w.icon }}</text>
          </view>
        </view>
      </view>
    </view>

    <view class="action-section">
      <button class="btn-primary submit-btn" @click="submitRecord" :disabled="!canSubmit">
        <text v-if="!isSubmitting">发布记录</text>
        <text v-else>发布中...</text>
      </button>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, reactive } from 'vue'
import { updateRecord, createRecord, uploadImage } from '@/api/record.js'



const coverImage = ref('')
const isSubmitting = ref(false)
let addressObj=reactive({})
const formData = ref({
  title: '',
  category: '',
  description: '',
  location: '',
  weather: '',
  latitude: null,
  longitude: null,
})


const categories = [
  { id: 'plant', name: '植物', icon: '🌸' },
  { id: 'animal', name: '动物', icon: '🦋' },
  { id: 'insect', name: '昆虫', icon: '🐝' },
  { id: 'bird', name: '鸟类', icon: '🐦' },
  { id: 'cloud', name: '云彩', icon: '☁️' },
  { id: 'sunrise', name: '日出日落', icon: '🌅' },
  { id: 'rain', name: '雨露', icon: '💧' },
  { id: 'other', name: '其他', icon: '🌿' }
]

const weatherOptions = [
  { icon: '☀️', label: '晴天' },
  { icon: '⛅', label: '多云' },
  { icon: '☁️', label: '阴天' },
  { icon: '🌧️', label: '雨天' },
  { icon: '🌤️', label: '晴朗' }
]

const canSubmit = computed(() => {
  return formData.value.title && formData.value.category && coverImage.value
})

const chooseImage = () => {
  uni.chooseImage({
    count: 1,
    sizeType: ['compressed'],
    sourceType: ['album', 'camera'],
    success: async (res) => {
      const tempFilePath = res.tempFilePaths[0]

      // #ifdef H5
      // H5 端：转 base64 用于本地预览
      const file = res.tempFiles[0]
      const reader = new FileReader()
      reader.onload = (e) => {
        coverImage.value = e.target.result  // base64 用于预览
      }
      reader.readAsDataURL(file)

      // 同时上传到服务器获取网络 URL
      try {
        const uploadUrl = await uploadImage(tempFilePath)
        coverImage.value = uploadUrl  // 存网络 URL
      } catch (err) {
        console.error('上传失败:', err)
      }
      // #endif

      // #ifndef H5
      // 小程序端：直接上传获取网络 URL
      try {
        const uploadUrl = await uploadImage(tempFilePath)
        coverImage.value=uploadUrl
      } catch (err) {
        console.error('上传失败:', err)
        uni.showToast({ title: '图片上传失败', icon: 'none' })
      }
      // #endif
    },
    fail:()=>{
      uni.showToast({ title: '选择图片失败', icon: 'none' })
    }
  })
}

const selectCategory = (cat) => {
  formData.value.category = cat.name
}

const selectWeather = (w) => {
  formData.value.weather = w.icon
}

const getLocation = () => {
  uni.chooseLocation({
    success: (res) => {
      console.log('位置名称：' + res.name);
      console.log('详细地址：' + res.address);
      console.log('纬度：' + res.latitude);
      console.log('经度：' + res.longitude);
      // 使用 Object.assign 保持响应式
      Object.assign(addressObj, res)
      formData.value.latitude = res.latitude
      formData.value.longitude = res.longitude
      formData.value.location = res.address
    },
    fail: () => {
      uni.showToast({
        title: '选择位置失败',
        icon: 'none'
      })
    }
  });
}

const submitRecord = async () => {
  if (!canSubmit.value) return

  isSubmitting.value = true
  console.log(formData.value, coverImage.value, new Date().toISOString())

  try {
    const recordData = {
      ...formData.value,
      coverImage: coverImage.value,
      createTime: new Date().toISOString()
    }
    const res=await createRecord(recordData)
    if (res) {
      uni.showToast({
        title: '发布成功！',
        icon: 'success'
      })

      setTimeout(() => {
        uni.switchTab({
          url: '/pages/calendar/calendar'
        })
      }, 1500)
      console.log(res)
    } else {
      throw new Error('提交失败')
    }
  } catch (e) {
    uni.showToast({
      title: '发布失败，请重试',
      icon: 'none'
    })
  } finally {
    isSubmitting.value = false
  }
}
</script>

<style scoped>
.container {
  min-height: 100vh;
  background-color: #FAFAFA;
  padding-bottom: 120rpx;
}

.page-header {
  padding: 40rpx 32rpx 32rpx;
  background: linear-gradient(135deg, #E8F5E9 0%, #FFFFFF 100%);
}

.page-title {
  font-size: 40rpx;
  font-weight: 700;
  color: #2E7D32;
  display: block;
}

.page-subtitle {
  font-size: 26rpx;
  color: #81C784;
  margin-top: 8rpx;
  display: block;
}

.upload-section {
  padding: 24rpx 32rpx;
}

.upload-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #FFFFFF;
  border: 2rpx dashed #81C784;
  border-radius: 24rpx;
  padding: 60rpx 0;
}

.upload-icon {
  font-size: 80rpx;
  margin-bottom: 24rpx;
}

.upload-text {
  font-size: 30rpx;
  color: #4CAF50;
  margin-bottom: 12rpx;
}

.upload-hint {
  font-size: 24rpx;
  color: #999;
}

.preview-area {
  position: relative;
}

.preview-image {
  width: 100%;
  height: 400rpx;
  border-radius: 24rpx;
  object-fit: cover;
}

.change-btn {
  position: absolute;
  bottom: 20rpx;
  right: 20rpx;
  background-color: rgba(0, 0, 0, 0.5);
  color: #FFFFFF;
  padding: 12rpx 24rpx;
  border-radius: 30rpx;
  font-size: 24rpx;
}

.form-section {
  padding: 0 32rpx;
}

.form-item {
  background-color: #FFFFFF;
  border-radius: 20rpx;
  padding: 24rpx;
  margin-bottom: 24rpx;
}

.form-label {
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 16rpx;
  display: block;
}

.form-input {
  font-size: 28rpx;
  color: #333;
  width: 100%;
}

.placeholder {
  color: #CCCCCC;
}

.form-textarea {
  font-size: 28rpx;
  color: #333;
  width: 100%;
  min-height: 160rpx;
  line-height: 1.6;
}

.char-count {
  font-size: 22rpx;
  color: #999;
  text-align: right;
  margin-top: 8rpx;
  display: block;
}

.category-select {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
}

.category-option {
  display: flex;
  align-items: center;
  padding: 12rpx 20rpx;
  background-color: #F5F5F5;
  border-radius: 30rpx;
  border: 2rpx solid transparent;
}

.category-option.active {
  background-color: #E8F5E9;
  border-color: #4CAF50;
}

.category-icon {
  font-size: 28rpx;
  margin-right: 8rpx;
}

.category-name {
  font-size: 24rpx;
  color: #666;
}

.category-option.active .category-name {
  color: #4CAF50;
}

.location-row {
  display: flex;
  align-items: center;
  padding: 16rpx 0;
}

.location-icon {
  font-size: 28rpx;
  margin-right: 12rpx;
}

.location-text {
  flex: 1;
  font-size: 28rpx;
  color: #666;
}

.location-arrow {
  font-size: 32rpx;
  color: #CCCCCC;
}

.weather-select {
  display: flex;
  gap: 20rpx;
}

.weather-option {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 80rpx;
  height: 80rpx;
  background-color: #F5F5F5;
  border-radius: 50%;
  border: 2rpx solid transparent;
}

.weather-option.active {
  background-color: #FFF8E1;
  border-color: #FFB74D;
}

.weather-icon {
  font-size: 40rpx;
}

.action-section {
  padding: 32rpx;
}

.submit-btn {
  width: 100%;
  height: 96rpx;
  line-height: 96rpx;
  font-size: 32rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.submit-btn[disabled] {
  opacity: 0.5;
}
</style>
