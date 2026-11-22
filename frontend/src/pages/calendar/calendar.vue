<template>
  <view class="container">
    <view class="page-header">
      <text class="page-title">我的记录</text>
      <text class="page-subtitle">{{ currentMonth }} · {{ records.length }} 条记录</text>
    </view>

    <view class="calendar-section">
      <view class="calendar-header">
        <view class="month-nav">
          <text class="nav-btn" @click="prevMonth">‹</text>
          <text class="month-title">{{ currentMonth }}</text>
          <text class="nav-btn" @click="nextMonth">›</text>
        </view>
        <text class="today-btn" @click="goToToday">今天</text>
      </view>

      <view class="calendar-grid">
        <view class="week-header">
          <text v-for="day in weekDays" :key="day" class="week-day">{{ day }}</text>
        </view>
        <view class="days-grid">
          <view v-for="(day, index) in calendarDays" :key="index" 
                :class="['day-cell', { 
                  empty: !day.date,
                  today: day.isToday,
                  hasRecord: day.hasRecord,
                  selected: !day.isToday && day.date?day.date === selectedDate:false
                }]"
                @click="selectDate(day)">
            <text v-if="day.date" class="day-number">{{ day.day }}</text>
            <view v-if="day.hasRecord" class="record-dot"></view>
          </view>
        </view>
      </view>
    </view>

    <view class="records-section">
      <view class="section-header" @click="goToRecord">
        <text class="section-title">{{ selectedDate ? formatSelectedDate() : '全部记录' }}</text>
        <text class="record-count">{{ selectedDateRecords.length }} 条 ></text>
      </view>

      <view class="records-list">
        <view v-for="record in selectedDateRecords" :key="record.id" 
              class="record-item" @click="goToDetail(record.id)">
          <image class="record-thumb" :src="record.cover_image" mode="aspectFill" />
          <view class="record-content">
            <text class="record-title">{{ record.title }}</text>
            <view class="record-meta">
              <text class="record-category nature-tag">{{ record.category }}</text>
              <text class="record-time">{{ record.create_time }}</text>
            </view>
            <text class="record-desc ellipsis-2">{{ record.description }}</text>
          </view>
          <view class="record-arrow">›</view>
        </view>

        <view v-if="selectedDateRecords.length === 0" class="empty-state">
          <text class="empty-icon">📅</text>
          <text class="empty-text">{{ selectedDate ? '这天还没有记录' : '暂无记录' }}</text>
          <button class="btn-secondary" @click="goToRecord">去记录</button>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getRecord } from '@/api/record'

const currentDate = ref(new Date())
const currentMonth = ref(`${currentDate.value.getFullYear()}年${currentDate.value.getMonth() + 1}月`)
const selectedDate = ref('')
const weekDays = ['日', '一', '二', '三', '四', '五', '六']

const records = ref([
])
onMounted(()=>{
  getRecords()
})
const goToRecord = () => {
  uni.switchTab({
    url: '/pages/index/index'
  })
}
const formatDate=(date)=>{
  if(!date) return ''
  return date.replace('T',' ').slice(0,10)
}
const getRecords = async () => {
  try {
    const data = await getRecord()
    records.value = data.map(item => ({
      ...item,
      create_time: formatDate(item.create_time)
    }))
    console.log('获取到的记录:', records.value)
  } catch (error) {
    console.error('获取记录失败:', error)
  }
}
const calendarDays = computed(() => {
  const year = currentDate.value.getFullYear()
  const month = currentDate.value.getMonth()
  const firstDay = new Date(year, month, 1).getDay()
  const daysInMonth = new Date(year, month + 1, 0).getDate()
  const today = new Date()
  console.log(year, month, firstDay, daysInMonth,today)
  
  const days = []
  for (let i = 0; i < firstDay; i++) {
    days.push({ date: '', day: '', isToday: false, hasRecord: false })
  }
  
  for (let d = 1; d <= daysInMonth; d++) {
    const dateStr = `${year}-${String(month + 1).padStart(2, '0')}-${String(d).padStart(2, '0')}`
    const isToday = today.getFullYear() === year && 
                    today.getMonth() === month && 
                    today.getDate() === d
    const hasRecord = records.value.some(r => r.create_time === dateStr)
    days.push({
      date: dateStr,
      day: d,
      isToday,
      hasRecord
    })
  }
  console.log(days)
  
  return days
})

// 格式化日期 "2026-06-08T13:12:03" → "2026-06-08"
const formatDateKey = (createTime) => {
  if (!createTime) return ''
  return createTime.split('T')[0]
}

const selectedDateRecords = computed(() => {
  if (!selectedDate.value) return records.value
  const list=records.value.filter(item => {
    return formatDateKey(item.create_time) == selectedDate.value
  })
  return list
})

const prevMonth = () => {
  console.log(currentDate.value.getFullYear(), currentDate.value.getMonth())
  currentDate.value = new Date(currentDate.value.getFullYear(), currentDate.value.getMonth() - 1, 1)
  console.log(currentDate.value.getFullYear(), currentDate.value.getMonth())
  console.log(currentDate.value)
  currentMonth.value = `${currentDate.value.getFullYear()}年${currentDate.value.getMonth() + 1}月`
}

const nextMonth = () => {
  currentDate.value = new Date(currentDate.value.getFullYear(), currentDate.value.getMonth() + 1, 1)
  currentMonth.value = `${currentDate.value.getFullYear()}年${currentDate.value.getMonth() + 1}月`
}

const goToToday = () => {
  selectedDate.value = ''
}

const selectDate = (day) => {
  if (day.date) {
    selectedDate.value = day.date
    console.log(selectedDate.value)
  }
  if (day.isToday) {
    selectedDate.value = ''
  }
}

const formatSelectedDate = () => {
  if (!selectedDate.value) return ''
  const [, month, day] = selectedDate.value.split('-')
  return `${parseInt(month)}月${parseInt(day)}日`
}

const goToDetail = (id) => {
  uni.navigateTo({
    url: `/pages/detail/detail?id=${id}`
  })
}
</script>

<style scoped>
.container {
  min-height: 100vh;
  background-color: #FAFAFA;
  padding-bottom: 120rpx;
}

.page-header {
  padding: 40rpx 32rpx 24rpx;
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

.calendar-section {
  padding: 0 32rpx 24rpx;
}

.calendar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24rpx;
}

.month-nav {
  display: flex;
  align-items: center;
}

.nav-btn {
  font-size: 40rpx;
  color: #4CAF50;
  padding: 0 20rpx;
}

.month-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
  min-width: 160rpx;
  text-align: center;
}

.today-btn {
  font-size: 26rpx;
  color: #4CAF50;
  padding: 8rpx 20rpx;
  background-color: #E8F5E9;
  border-radius: 20rpx;
}

.calendar-grid {
  background-color: #FFFFFF;
  border-radius: 24rpx;
  padding: 24rpx;
  box-shadow: 0 4rpx 16rpx rgba(76, 175, 80, 0.08);
}

.week-header {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  margin-bottom: 16rpx;
}

.week-day {
  text-align: center;
  font-size: 24rpx;
  color: #999;
  padding: 8rpx 0;
}

.days-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 8rpx;
}

.day-cell {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 12rpx 0;
  border-radius: 50%;
}

.day-cell.empty {
  background-color: transparent;
}

.day-cell.today .day-number {
  background-color: #4CAF50;
  color: #FFFFFF;
}

.day-cell.selected {
  background-color: #E8F5E9;
}

.day-cell.selected .day-number {
  color: #4CAF50;
  font-weight: 600;
}

.day-number {
  font-size: 28rpx;
  color: #333;
  width: 56rpx;
  height: 56rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
}

.record-dot {
  width: 8rpx;
  height: 8rpx;
  background-color: #4CAF50;
  border-radius: 50%;
  margin-top: 4rpx;
}

.records-section {
  padding: 0 32rpx;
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

.record-count {
  font-size: 24rpx;
  color: #999;
}

.records-list {
  display: flex;
  flex-direction: column;
  gap: 24rpx;
}

.record-item {
  display: flex;
  align-items: center;
  background-color: #FFFFFF;
  border-radius: 24rpx;
  padding: 20rpx;
  box-shadow: 0 4rpx 16rpx rgba(76, 175, 80, 0.08);
}

.record-thumb {
  width: 160rpx;
  height: 160rpx;
  border-radius: 16rpx;
  object-fit: cover;
  flex-shrink: 0;
}

.record-content {
  flex: 1;
  margin-left: 20rpx;
  overflow: hidden;
}

.record-title {
  font-size: 30rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 8rpx;
  display: block;
}

.record-meta {
  display: flex;
  align-items: center;
  margin-bottom: 8rpx;
}

.record-category {
  font-size: 20rpx;
  margin-right: 12rpx;
}

.record-time {
  font-size: 22rpx;
  color: #999;
}

.record-desc {
  font-size: 24rpx;
  color: #666;
  line-height: 1.5;
}

.ellipsis-2 {
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.record-arrow {
  font-size: 40rpx;
  color: #CCCCCC;
  margin-left: 12rpx;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 60rpx 0;
  background-color: #FFFFFF;
  border-radius: 24rpx;
}

.empty-icon {
  font-size: 60rpx;
  margin-bottom: 16rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
  margin-bottom: 24rpx;
}
</style>
