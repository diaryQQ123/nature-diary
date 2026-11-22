import axios from 'axios'

// 创建 axios 实例
// #ifdef H5
const baseURL = '/api'
// #endif

// #ifndef H5
const baseURL = 'http://localhost:8000'
// #endif

const request = axios.create({
  baseURL,
  timeout: 10000,
  header: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
request.interceptors.request.use(
  config => {
    // 可以在这里添加 token 等通用配置
    return config
  },
  error => {
    console.error('请求错误:', error)
    return Promise.reject(error)
  }
)

// 响应拦截器
request.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    console.error('响应错误:', error)
    return Promise.reject(error)
  }
)

export default request
