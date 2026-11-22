<template>
  <view class="container">
    <!-- 头像区域 -->
    <view class="avatar-section">
      <button class="avatar-btn" open-type="chooseAvatar" @chooseavatar="onChooseAvatar">
        <image class="avatar" :src="formData.avatar_url || 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=200'" mode="aspectFill"></image>
        <view class="avatar-edit">
          <uni-icons type="camera" size="16" color="#fff"></uni-icons>
        </view>
      </button>
      <text class="avatar-tip">点击更换头像</text>
    </view>

    <!-- 表单区域 -->
    <view class="form-section">
      <!-- 昵称 -->
      <view class="form-item">
        <text class="form-label">昵称</text>
        <input class="form-input" v-model="formData.nickname" placeholder="请输入昵称" placeholder-class="placeholder" />
      </view>

      <!-- 个人简介 -->
      <view class="form-item">
        <text class="form-label">个人简介</text>
        <textarea class="form-textarea" v-model="formData.bio" placeholder="介绍一下自己吧~" placeholder-class="placeholder" maxlength="200" />
        <text class="word-count">{{ formData.bio?.length || 0 }}/200</text>
      </view>
    </view>

    <!-- 保存按钮 -->
    <view class="btn-section">
      <button class="save-btn" :disabled="saving" @click="saveProfile">
        <text v-if="!saving">保存</text>
        <text v-else>保存中...</text>
      </button>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getUserInfo, updateUserInfo } from '@/api/user.js'

const formData = ref({
  nickname: '',
  bio: '',
  avatar_url: ''
})

const saving = ref(false)
const userId = ref(1)

// 获取用户信息
const loadUserInfo = async () => {
  try {
    const data = await getUserInfo()
    formData.value = {
      nickname: data.nickname || '自然爱好者',
      bio: data.bio || '',
      avatar_url: data.avatar_url || ''
    }
  } catch (error) {
    console.error('获取用户信息失败:', error)
  }
}

// 选择头像
const onChooseAvatar = (e) => {
  const avatarUrl = e.detail.avatarUrl
  formData.value.avatar_url = avatarUrl
}

// 保存资料
const saveProfile = async () => {
  if (saving.value) return
  
  saving.value = true
  try {
    await updateUserInfo(formData.value)
    uni.showToast({
      title: '保存成功',
      icon: 'success'
    })
    // 延迟返回，让用户看到提示
    setTimeout(() => {
      uni.navigateBack()
    }, 1000)
  } catch (error) {
    uni.showToast({
      title: '保存失败',
      icon: 'none'
    })
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  loadUserInfo()
})
</script>

<style lang="scss" scoped>
.container {
  min-height: 100vh;
  background: linear-gradient(180deg, #f5f9f5 0%, #ffffff 100%);
  padding: 40rpx;
}

.avatar-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 60rpx 0;
}

.avatar-btn {
  width: 180rpx;
  height: 180rpx;
  padding: 0;
  margin: 0;
  border: none;
  border-radius: 50%;
  background: transparent;
  position: relative;
}

.avatar-btn::after {
  border: none;
}

.avatar {
  width: 180rpx;
  height: 180rpx;
  border-radius: 50%;
  border: 6rpx solid #4CAF50;
  box-shadow: 0 8rpx 24rpx rgba(76, 175, 80, 0.3);
}

.avatar-edit {
  position: absolute;
  bottom: 0;
  right: 0;
  width: 56rpx;
  height: 56rpx;
  background: #4CAF50;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 4rpx solid #fff;
}

.avatar-tip {
  margin-top: 20rpx;
  font-size: 24rpx;
  color: #999;
}

.form-section {
  background: #fff;
  border-radius: 24rpx;
  padding: 40rpx;
  box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.05);
}

.form-item {
  margin-bottom: 40rpx;
  
  &:last-child {
    margin-bottom: 0;
  }
}

.form-label {
  display: block;
  font-size: 28rpx;
  color: #333;
  font-weight: 500;
  margin-bottom: 16rpx;
}

.form-input {
  width: 100%;
  height: 88rpx;
  background: #f8f8f8;
  border-radius: 16rpx;
  padding: 0 24rpx;
  font-size: 28rpx;
  color: #333;
}

.placeholder {
  color: #ccc;
}

.form-textarea {
  width: 100%;
  height: 200rpx;
  background: #f8f8f8;
  border-radius: 16rpx;
  padding: 24rpx;
  font-size: 28rpx;
  color: #333;
  box-sizing: border-box;
  line-height: 1.6;
}

.word-count {
  display: block;
  text-align: right;
  font-size: 24rpx;
  color: #ccc;
  margin-top: 12rpx;
}

.btn-section {
  margin-top: 60rpx;
  padding: 0 20rpx;
}

.save-btn {
  width: 100%;
  height: 96rpx;
  background: linear-gradient(135deg, #4CAF50 0%, #81C784 100%);
  border-radius: 48rpx;
  color: #fff;
  font-size: 32rpx;
  font-weight: 500;
  display: flex;
  align-items: center;
  justify-content: center;
  border: none;
  box-shadow: 0 8rpx 24rpx rgba(76, 175, 80, 0.3);
}

.save-btn[disabled] {
  background: #ccc;
  box-shadow: none;
}

.save-btn::after {
  border: none;
}
</style>
