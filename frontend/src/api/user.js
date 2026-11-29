import { getRecord, updateRecord } from '@/api/record.js'

//const API_BASE = process.env.NODE_ENV === 'development' ? '/api' : 'http://localhost:8000/api'
// H5 网页
// #ifdef H5
const API_BASE = '/api'
// #endif

// 微信小程序（目前仅用于开发调试）
// #ifdef MP-WEIXIN
const API_BASE = 'http://118.25.105.38:8081/api'
// #endif

// 获取当前用户信息（从 localStorage 或其他地方获取 userId）
const getUserId = () => {
  try {
    const userInfo = uni.getStorageSync('userInfo')
    return userInfo?.id || 1
  } catch {
    return 1
  }
}

export const getUserInfo = () => {
  return new Promise((resolve, reject) => {
    uni.request({
      url: `${API_BASE}/users/${getUserId()}`,
      method: 'GET',
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else {
          reject(new Error('获取用户信息失败'))
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}

export const updateUserInfo = (data) => {
  return new Promise((resolve, reject) => {
    uni.request({
      url: `${API_BASE}/users/${getUserId()}`,
      method: 'PUT',
      data,
      header: { 'Content-Type': 'application/json' },
      success: (res) => {
        if (res.statusCode === 200) {
          // 更新本地存储
          uni.setStorageSync('userInfo', res.data)
          resolve(res.data)
        } else {
          reject(new Error('更新失败'))
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}
