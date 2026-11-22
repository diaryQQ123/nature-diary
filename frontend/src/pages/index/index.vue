<template>
  <view class="container">
    <view class="header">
      <view class="logo-area">
        <text class="logo-text">🌿 自然录</text>
        <text class="subtitle">记录身边的美好自然</text>
      </view>
      <view class="weather-badge" @click="checkWeather">
        <text class="weather-icon">{{ weatherIcon }}</text>
        <text class="weather-text">{{ weatherText }}</text>
      </view>
    </view>

    <view class="search-bar">
      <input class="search-input" placeholder="搜索自然记录..." v-model="searchKeyword" @confirm="handleSearch" />
      <view class="search-btn" @click="handleSearch">
        <text class="icon">🔍</text>
      </view>
    </view>

    <view class="category-scroll">
      <scroll-view scroll-x="true" class="category-list">
        <view v-for="cat in categories" :key="cat.id" 
              :class="['category-item', { active: selectedCategory === cat.id }]"
              @click="selectCategory(cat.id)">
          <text class="category-icon">{{ cat.icon }}</text>
          <text class="category-name">{{ cat.name }}</text>
        </view>
      </scroll-view>
    </view>

    <view class="content-section">
      <view class="section-header">
        <text class="section-title">{{ selectedCategory === 'all' ? '最新发现' : '分类浏览' }}</text>
        <text class="section-more" @click="navigateToRecord">查看全部 →</text>
      </view>

      <view class="records-grid">
        <view v-for="item in filteredRecords" :key="item.id" class="record-card">
          <image class="record-image" :src="item.cover_image" mode="aspectFill" @click="goToDetail(item.id)"/>
          <view class="record-overlay">
            <text class="record-category nature-tag">{{ getCategoryName(item.category) }}</text>
          </view>
          <view class="record-info">
            <text class="record-title ellipsis">{{ item.title }}</text>
            <view class="record-meta">
              <text class="record-date">{{ formatDate(item.create_time) }}</text>
              <view class="record-likes" >
                <text class="heart-icon" @click="toggleLike(item)">{{ item.is_liked ? '❤️' : '🤍'  }}</text>
                <text class="like-count">{{ item.likes }}</text>
              </view>
            </view>
          </view>
        </view>
      </view>

      <view v-if="filteredRecords.length === 0" class="empty-state">
        <text class="empty-icon">🌱</text>
        <text class="empty-text">暂无记录</text>
        <text class="empty-hint">开始记录你的第一个自然发现吧</text>
        <button class="btn-primary" @click="navigateToRecord">立即记录</button>
      </view>
    </view>

    <view class="tips-section">
      <view class="tips-card">
        <text class="tips-title">💡 今日自然小贴士</text>
        <text class="tips-content">{{ dailyTip }}</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { getRecord, updateRecord } from '@/api/record.js'

const searchKeyword = ref('')
const selectedCategory = ref('all')
const weatherIcon = ref('☀️')
const weatherText = ref('晴 26°C')

const categories = [
  { id: 'all', name: '全部', icon: '🌿' },
  { id: 'plant', name: '植物', icon: '🌸' },
  { id: 'animal', name: '动物', icon: '🦋' },
  { id: 'insect', name: '昆虫', icon: '🐝' },
  { id: 'bird', name: '鸟类', icon: '🐦' },
  { id: 'cloud', name: '云彩', icon: '☁️' },
  { id: 'sunrise', name: '日出日落', icon: '🌅' },
  { id: 'rain', name: '雨露', icon: '💧' }
]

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

const records = ref([])

const dailyTips = [
  '观察植物叶片的脉络，可以了解它的生长环境',
  '清晨是拍摄露珠和花卉的最佳时间',
  '雨后的草地经常能发现有趣的小生物',
  '注意天空中云朵的形状，可能预示天气变化',
  '保持安静，更容易观察到野生动物'
]

const dailyTip = ref('')

const filteredRecords = computed(() => {
  let result = records.value
  if (selectedCategory.value !== 'all') {
    result = result.filter(item => item.category === selectedCategory.value)
  }
  if (searchKeyword.value) {
    result = result.filter(item => item.title.includes(searchKeyword.value))
  }
  return result
})

const selectCategory = (id) => {
  selectedCategory.value = id
  console.log('选择的分类:', id)

}

const handleSearch = () => {
  // Search functionality
}

const checkWeather = () => {
  uni.showToast({
    title: '天气功能开发中',
    icon: 'none'
  })
}

const navigateToRecord = () => {
  uni.switchTab({
    url: '/pages/record/record'
  })
}

const goToDetail = (id) => {
  uni.navigateTo({
    url: `/pages/detail/detail?id=${id}`
  })
}
const getRecords = async () => {
  try {
    const data = await getRecord()
    records.value = data
    console.log('获取到的记录:', records.value)
  } catch (error) {
    console.error('获取记录失败:', error)
  }
}

onMounted(() => {
  const randomIndex = Math.floor(Math.random() * dailyTips.length)
  dailyTip.value = dailyTips[randomIndex]
  getRecords()
})

// 每次页面显示时刷新数据（从详情页返回时触发）
onShow(() => {
  console.log('页面显示时刷新数据')
  getRecords()
})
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
</script>

<style scoped>
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 60rpx 32rpx 32rpx;
  background: linear-gradient(135deg, #E8F5E9 0%, #FFFFFF 100%);
}

.logo-area {
  display: flex;
  flex-direction: column;
}

.logo-text {
  font-size: 44rpx;
  font-weight: 700;
  color: #2E7D32;
}

.subtitle {
  font-size: 24rpx;
  color: #81C784;
  margin-top: 8rpx;
}

.weather-badge {
  display: flex;
  align-items: center;
  background-color: rgba(255, 255, 255, 0.9);
  padding: 16rpx 24rpx;
  border-radius: 30rpx;
  box-shadow: 0 4rpx 12rpx rgba(76, 175, 80, 0.1);
}

.weather-icon {
  font-size: 32rpx;
  margin-right: 8rpx;
}

.weather-text {
  font-size: 24rpx;
  color: #666;
}

.search-bar {
  display: flex;
  align-items: center;
  margin: 0 32rpx 24rpx;
  background-color: #FFFFFF;
  border-radius: 50rpx;
  padding: 16rpx 24rpx;
  box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.05);
}

.search-input {
  flex: 1;
  font-size: 28rpx;
  color: #333;
}

.search-btn {
  padding: 8rpx 16rpx;
}

.icon {
  font-size: 32rpx;
}

.category-scroll {
  margin-bottom: 24rpx;
}

.category-list {
  white-space: nowrap;
  padding: 0 24rpx;
}

.category-item {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  margin-right: 32rpx;
  padding: 16rpx 24rpx;
  background-color: #FFFFFF;
  border-radius: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.03);
}

.category-item.active {
  background: linear-gradient(135deg, #4CAF50 0%, #81C784 100%);
}

.category-item.active .category-icon,
.category-item.active .category-name {
  color: #FFFFFF;
}

.category-icon {
  font-size: 36rpx;
  margin-bottom: 8rpx;
}

.category-name {
  font-size: 22rpx;
  color: #666;
}

.content-section {
  padding: 0 24rpx;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24rpx;
}

.section-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
}

.section-more {
  font-size: 24rpx;
  color: #4CAF50;
}

.records-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24rpx;
}

.record-card {
  position: relative;
  background-color: #FFFFFF;
  border-radius: 24rpx;
  overflow: hidden;
  box-shadow: 0 4rpx 16rpx rgba(76, 175, 80, 0.08);
}

.record-image {
  width: 100%;
  height: 240rpx;
  object-fit: cover;
}

.record-overlay {
  position: absolute;
  top: 16rpx;
  left: 16rpx;
}

.record-category {
  font-size: 20rpx;
  background-color: rgba(255, 255, 255, 0.95);
  color: #4CAF50;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
}

.record-info {
  padding: 20rpx;
}

.record-title {
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 12rpx;
}

.record-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.record-date {
  font-size: 22rpx;
  color: #999;
}

.record-likes {
  display: flex;
  align-items: center;
}

.heart-icon {
  font-size: 24rpx;
  color: #E57373;
  margin-right: 6rpx;
}

.like-count {
  font-size: 22rpx;
  color: #999;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 80rpx 0;
}

.empty-icon {
  font-size: 80rpx;
  margin-bottom: 24rpx;
}

.empty-text {
  font-size: 32rpx;
  color: #333;
  margin-bottom: 12rpx;
}

.empty-hint {
  font-size: 26rpx;
  color: #999;
  margin-bottom: 40rpx;
}

.tips-section {
  padding: 24rpx;
  margin-bottom: 120rpx;
}

.tips-card {
  background: linear-gradient(135deg, #E8F5E9 0%, #F1F8E9 100%);
  border-radius: 24rpx;
  padding: 32rpx;
}

.tips-title {
  font-size: 28rpx;
  font-weight: 600;
  color: #2E7D32;
  margin-bottom: 16rpx;
  display: block;
}

.tips-content {
  font-size: 26rpx;
  color: #555;
  line-height: 1.8;
}
</style>
