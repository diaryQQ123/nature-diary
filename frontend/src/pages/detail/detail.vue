<template>
  <view class="container">
    <view class="detail-header">
      <view class="back-btn" @click="goBack">
        <text>‹</text>
      </view>
      <view class="share-btn" @click="shareRecord">
        <text>↗</text>
      </view>
    </view>

    <view class="image-section">
      <image class="main-image" :src="record.cover_image" mode="aspectFill" />
      <view class="image-overlay">
        <text class="category-badge nature-tag">{{ getCategoryName(record.category) }}</text>
      </view>
    </view>

    <view class="content-section">
      <view class="title-row">
        <text class="record-title">{{ record.title }}</text>
        <view class="like-btn" @click="toggleLike(record)">
          <text :class="['heart-icon', { active: record.is_liked }]">{{ record.is_liked ? '❤️' : '🤍' }}</text>
          <text class="like-count">{{ record.likes }}</text>
        </view>
      </view>

      <view class="meta-row">
        <view class="meta-item">
          <text class="meta-icon">📅</text>
          <text class="meta-text">{{ formatDate(record.create_time) }}</text>
        </view>
        <view class="meta-item" v-if="record.location">
          <text class="meta-icon">📍</text>
          <text class="meta-text">{{ record.location }}</text>
        </view>
        <view class="meta-item">
          <text class="meta-icon">{{ record.weather }}</text>
          <text class="meta-text">天气</text>
        </view>
      </view>

      <view class="divider"></view>

      <view class="description-section">
        <text class="section-label">描述</text>
        <text class="description-text">{{ record.description }}</text>
      </view>

      <view class="tags-section">
        <text class="section-label">标签</text>
        <view class="tags-list">
          <text class="nature-tag"># {{ getCategoryName(record.category) }}</text>
        </view>
      </view>
    </view>

    <view class="related-section">
      <text class="section-title">更多发现</text>
      <scroll-view scroll-x="true" class="related-scroll">
        <view v-for="item in relatedRecords" :key="item.id" class="related-card" @click="goToRelated(item.id)">
          <image class="related-image" :src="item.cover_image" mode="aspectFill" />
          <text class="related-title ellipsis">{{ item.title }}</text>
        </view>
      </scroll-view>
    </view>
  </view>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { getRecordById, getRecord, updateRecord } from '@/api/record'

// 英文 → 中文 映射
const categoryMap = {
  'plant': '植物',
  'animal': '动物',
  'insect': '昆虫',
  'bird': '鸟类',
  'cloud': '云彩',
  'sunrise': '日出日落',
  'rain': '雨露'
}

// 获取分类中文名
const getCategoryName = (categoryId) => {
  return categoryMap[categoryId] || categoryId
}

// 格式化日期 "2026-06-01T21:33:04" → "2026-06-01 21:33"
const formatDate = (dateStr) => {
  if (!dateStr) return ''
  return dateStr.replace('T', ' ').slice(0, 16)
}

const isLiked = ref(false)
const recordId = ref(null)
const record = ref({})
const relatedRecords = ref([])
// 获取页面参数
onLoad((options) => {
  if (options.id) {
    recordId.value = options.id
  }
})
onMounted(()=>{
  getValue()
})
const goBack = () => {
  uni.navigateBack()
}

const toggleLike = (record) => {
  record.is_liked = !record.is_liked
  console.log(record.is_liked)
  if (record.is_liked) {
    record.likes++
    uni.showToast({
      title: '已点赞',
      icon: 'success'
    })
  } else {
    record.likes--
  }
  updateRecord(record.id,{
    ...record,
    is_liked: record.is_liked,
    likes: record.likes
  })
}

const shareRecord = () => {
  uni.showShareMenu({
    withShareTicket: true
  })
}

const goToRelated = (id) => {
  uni.redirectTo({
    url: `/pages/detail/detail?id=${id}`
  })
}
const getValue = async () => {
  try {
    const recordList = await getRecord()
    console.log('获取到的记录id:', recordId.value)
    if (recordList && recordList.length > 0) {
      record.value = recordList.find(item => item.id == recordId.value) || recordList[0]
      relatedRecords.value = recordList.filter(item => item.id != recordId.value)
      relatedRecords.value = relatedRecords.value.slice(0, 4)
    }
  } catch (error) {
    console.error('获取记录失败:', error)
    uni.showToast({
      title: '网络请求超时',
      icon: 'none'
    })
  }
}
onMounted(()=>{
   // 已改用 onLoad 获取数据
})
</script>

<style scoped>
.container {
  min-height: 100vh;
  background-color: #FAFAFA;
  padding-bottom: 120rpx;
}

.detail-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 60rpx 32rpx 20rpx;
  z-index: 100;
}

.back-btn,
.share-btn {
  width: 70rpx;
  height: 70rpx;
  background-color: rgba(0, 0, 0, 0.3);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.back-btn text,
.share-btn text {
  font-size: 40rpx;
  color: #FFFFFF;
}

.image-section {
  position: relative;
}

.main-image {
  width: 100%;
  height: 500rpx;
  object-fit: cover;
}

.image-overlay {
  position: absolute;
  bottom: 24rpx;
  left: 24rpx;
}

.category-badge {
  font-size: 24rpx;
  background-color: rgba(255, 255, 255, 0.95);
  color: #4CAF50;
  padding: 10rpx 24rpx;
  border-radius: 30rpx;
}

.content-section {
  background-color: #FFFFFF;
  margin: -40rpx 32rpx 0;
  border-radius: 32rpx 32rpx 0 0;
  padding: 40rpx 32rpx;
  position: relative;
  z-index: 10;
}

.title-row {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 24rpx;
}

.record-title {
  flex: 1;
  font-size: 40rpx;
  font-weight: 700;
  color: #333;
  line-height: 1.4;
}

.like-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-left: 24rpx;
}

.heart-icon {
  font-size: 48rpx;
}

.like-count {
  font-size: 22rpx;
  color: #999;
  margin-top: 4rpx;
}

.meta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 24rpx;
}

.meta-item {
  display: flex;
  align-items: center;
}

.meta-icon {
  font-size: 28rpx;
  margin-right: 8rpx;
}

.meta-text {
  font-size: 24rpx;
  color: #666;
}

.divider {
  height: 1rpx;
  background-color: #F0F0F0;
  margin: 32rpx 0;
}

.section-label {
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 16rpx;
  display: block;
}

.description-section {
  margin-bottom: 32rpx;
}

.description-text {
  font-size: 28rpx;
  color: #555;
  line-height: 1.8;
}

.tags-section {
  margin-bottom: 24rpx;
}

.tags-list {
  display: flex;
  flex-wrap: wrap;
  gap: 12rpx;
}

.related-section {
  padding: 32rpx;
}

.section-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 24rpx;
  display: block;
}

.related-scroll {
  white-space: nowrap;
}

.related-card {
  display: inline-block;
  width: 200rpx;
  margin-right: 20rpx;
}

.related-image {
  width: 200rpx;
  height: 200rpx;
  border-radius: 20rpx;
  object-fit: cover;
  margin-bottom: 12rpx;
}

.related-title {
  font-size: 26rpx;
  color: #333;
  display: block;
}

.ellipsis {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
