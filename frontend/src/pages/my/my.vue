<template>
  <view class="container">
    <view class="profile-header">
      <view class="profile-bg"></view>
      <view class="login-bar" v-if="!userInfo || !userInfo.nickname">
        <text class="login-greeting">嗨~</text>
        <button class="login-btn" @click="login">立即登录</button>
      </view>
      <view class="profile-info" v-else>
        <button class="avatar-wrapper" open-type="chooseAvatar" @chooseavatar="onChooseAvatar">
          <image class="avatar" :src="userInfo.avatarUrl" mode="aspectFill" v-if="userInfo.avatarUrl"></image>
        </button>
        <view class="user-details" v-if="userInfo">
          <text class="username" >{{ userInfo.nickname }}</text>
          <text class="user-bio">{{ userInfo.signature }}</text>
        </view>
        <view class="edit-btn" @click="editProfile">
          <text>编辑</text>
        </view>
      </view>
    </view>

    <view class="stats-section">
      <view class="stat-item">
        <text class="stat-number">{{ stats.records }}</text>
        <text class="stat-label">记录</text>
      </view>
      <view class="stat-divider"></view>
      <view class="stat-item">
        <text class="stat-number">{{ stats.days }}</text>
        <text class="stat-label">天数</text>
      </view>
      <view class="stat-divider"></view>
      <view class="stat-item">
        <text class="stat-number">{{ stats.likes }}</text>
        <text class="stat-label">获赞</text>
      </view>
    </view>

    <view class="menu-section">
      <view class="menu-item" @click="navigateTo('favorites')">
        <text class="menu-icon">❤️</text>
        <text class="menu-text">我的收藏</text>
        <text class="menu-arrow">›</text>
      </view>
      <view class="menu-item" @click="navigateTo('following')">
        <text class="menu-icon">🌿</text>
        <text class="menu-text">我的关注</text>
        <text class="menu-arrow">›</text>
      </view>
      <view class="menu-item" @click="navigateTo('share')">
        <text class="menu-icon">📤</text>
        <text class="menu-text">分享自然录</text>
        <text class="menu-arrow">›</text>
      </view>
    </view>

    <view class="menu-section">
      <view class="menu-item" @click="navigateTo('settings')">
        <text class="menu-icon">⚙️</text>
        <text class="menu-text">设置</text>
        <text class="menu-arrow">›</text>
      </view>
      <view class="menu-item" @click="navigateTo('feedback')">
        <text class="menu-icon">💬</text>
        <text class="menu-text">意见反馈</text>
        <text class="menu-arrow">›</text>
      </view>
      <view class="menu-item" @click="navigateTo('about')">
        <text class="menu-icon">ℹ️</text>
        <text class="menu-text">关于我们</text>
        <text class="menu-arrow">›</text>
      </view>
    </view>

    <view class="tip-section">
      <view class="tip-card">
        <image class="tip-image" src="https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=600"
          mode="aspectFill" />
        <view class="tip-overlay">
          <text class="tip-title">自然录 v1.0</text>
          <text class="tip-desc">记录美好，分享自然</text>
        </view>
      </view>
    </view>

    <view class="footer">
      <text class="footer-text">用 ❤️ 打造 · 清新自然</text>
    </view>
  </view>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'

const stats = ref({
  records: 26,
  days: 18,
  likes: 342
})
const userInfo = reactive({})
const onChooseAvatar = (e) => {
  userInfo.avatarUrl = e.detail.avatarUrl
  console.log(userInfo.avatarUrl)
}
onMounted(() => {
  getUserProfile()
})
const getUserProfile=()=> {
  if (!uni.getUserProfile) {
    uni.showToast({
      title: '当前环境不支持',
      icon: 'none'
    })
    return
  }

}
const editProfile = () => {
  // uni.showToast({
  //   title: '编辑功能开发中',
  //   icon: 'none'
  // })
  uni.navigateTo({
    url: '/pages/editProfile/editProfile?id=' + getUserId()
  })
}

const navigateTo = (page) => {
  const pageMap = {
    favorites: '我的收藏',
    following: '我的关注',
    share: '分享自然录',
    settings: '设置',
    feedback: '意见反馈',
    about: '关于我们'
  }
  uni.showToast({
    title: `${pageMap[page] || page}功能开发中`,
    icon: 'none'
  })
}
</script>

<style scoped>
.container {
  min-height: 100vh;
  background-color: #FAFAFA;
  padding-bottom: 120rpx;
}

.profile-header {
  position: relative;
  width: 100%;
  padding-top: 120rpx;
  padding-bottom: 40rpx;
  box-sizing: border-box;
}

.profile-bg {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 320rpx;
  background: linear-gradient(135deg, #4CAF50 0%, #81C784 50%, #A5D6A7 100%);
  border-radius: 60rpx 60rpx;
}

.login-bar {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 80rpx;
  padding-left:100rpx;
  margin-top: 130rpx;
  width: 100%;
  box-sizing: border-box;
}

.login-greeting {
  font-size: 36rpx;
  font-weight: 700;
  color: #FFFFFF;
}

.login-btn {
  margin: 0 !important;
  margin-top: -10rpx !important;
  background: rgba(255, 255, 255, 0.95);
  color: #4CAF50;
  font-size: 28rpx;
  font-weight: 500;
  border: none;
  border-radius: 40rpx;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.1);
}

.login-btn::after {
  border: none;
}

.profile-info {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32rpx;
  margin-top: 50rpx;
}

.avatar-wrapper {
  width: 140rpx;
  height: 140rpx;
  padding: 0;
  margin: 0;
  border: 4rpx solid rgba(76, 175, 80, 0.3);
  border-radius: 50%;
  background: transparent;
  line-height: 140rpx;
  text-align: center;
  display: flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
}

.avatar-wrapper::after {
  border: none;
}

.avatar {
  width: 140rpx;
  height: 140rpx;
  border-radius: 50%;
  border: 6rpx solid #FFFFFF;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.1);
}

.login-text {
  font-size: 24rpx;
  color: #2E7D32;
  text-align: center;
  line-height: 1.2;
}

.user-details {
  flex: 1;
  margin-left: 24rpx;
  min-width: 0;
}

.username {
  font-size: 36rpx;
  font-weight: 700;
  color: #FFFFFF;
  display: block;
  margin-bottom: 8rpx;
  min-height: 40rpx;
}

.user-bio {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.9);
  min-height: 28rpx;
}

.edit-btn {
  background-color: rgba(255, 255, 255, 0.2);
  padding: 12rpx 24rpx;
  border-radius: 30rpx;
  border: 2rpx solid rgba(255, 255, 255, 0.5);
}

.edit-btn text {
  font-size: 24rpx;
  color: #FFFFFF;
}

.stats-section {
  display: flex;
  justify-content: space-around;
  align-items: center;
  background-color: #FFFFFF;
  margin: -20rpx 32rpx 0;
  padding: 32rpx;
  border-radius: 24rpx;
  box-shadow: 0 8rpx 32rpx rgba(76, 175, 80, 0.12);
  position: relative;
  z-index: 1;
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-number {
  font-size: 40rpx;
  font-weight: 700;
  color: #4CAF50;
  margin-bottom: 8rpx;
}

.stat-label {
  font-size: 24rpx;
  color: #999;
}

.stat-divider {
  width: 2rpx;
  height: 60rpx;
  background-color: #E8E8E8;
}

.menu-section {
  margin: 32rpx;
  background-color: #FFFFFF;
  border-radius: 24rpx;
  overflow: hidden;
}

.menu-item {
  display: flex;
  align-items: center;
  padding: 32rpx;
  border-bottom: 1rpx solid #F5F5F5;
}

.menu-item:last-child {
  border-bottom: none;
}

.menu-icon {
  font-size: 36rpx;
  margin-right: 20rpx;
}

.menu-text {
  flex: 1;
  font-size: 30rpx;
  color: #333;
}

.menu-arrow {
  font-size: 36rpx;
  color: #CCCCCC;
}

.tip-section {
  margin: 0 32rpx 32rpx;
}

.tip-card {
  position: relative;
  height: 200rpx;
  border-radius: 24rpx;
  overflow: hidden;
}

.tip-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.tip-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 24rpx;
  background: linear-gradient(transparent, rgba(0, 0, 0, 0.6));
}

.tip-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #FFFFFF;
  display: block;
  margin-bottom: 4rpx;
}

.tip-desc {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.9);
}

.footer {
  text-align: center;
  padding: 32rpx;
}

.footer-text {
  font-size: 24rpx;
  color: #CCCCCC;
}
</style>
