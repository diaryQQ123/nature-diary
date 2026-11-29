// #ifdef H5
const API_BASE = '/api'
// #endif

// #ifdef MP-WEIXIN
const API_BASE = 'http://118.25.105.38:8081/api'
// #endif

// 获取所有记录
export const getRecord = () => {
  return new Promise((resolve, reject) => {
    uni.request({
      url: `${API_BASE}/records/`,
      method: 'GET',
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else {
          reject(res)
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}

// 获取单条记录（id 可选）
export const getRecordById = (id) => {
  return new Promise((resolve, reject) => {
    const url = id ? `${API_BASE}/records/${id}` : `${API_BASE}/records/`
    uni.request({
      url: url,
      method: 'GET',
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else {
          reject(res)
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}

// 创建记录
export const createRecord = (data) => {
  return new Promise((resolve, reject) => {
    uni.request({
      url: `${API_BASE}/records/`,
      method: 'POST',
      data: data,
      header: {
        'Content-Type': 'application/json'
      },
      success: (res) => {
        if (res.statusCode === 201) {
          console.log(res.data)
          resolve(res.data)
        } else {
          reject(res)
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}

// 更新记录
export const updateRecord = (id, data) => {
  return new Promise((resolve, reject) => {
    uni.request({
      url: `${API_BASE}/records/${id}`,
      method: 'PUT',
      data: data,
      header: {
        'Content-Type': 'application/json'
      },
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else {
          reject(res)
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}

// 删除记录
export const deleteRecord = (id) => {
  return new Promise((resolve, reject) => {
    uni.request({
      url: `${API_BASE}/records/${id}`,
      method: 'DELETE',
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else {
          reject(res)
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}

// 上传图片，返回网络 URL
export const uploadImage = (filePath) => {
  return new Promise((resolve, reject) => {
    uni.uploadFile({
      url: `${API_BASE}/upload/image`,
      filePath: filePath,
      name: 'file',
      success: (res) => {
        if (res.statusCode === 200) {
          const data = JSON.parse(res.data)
          if (data.code === 200) {
            resolve(data.url)  // 返回网络 URL
          } else {
            reject(data.message)
          }
        } else {
          reject(res)
        }
      },
      fail: (err) => {
        reject(err)
      }
    })
  })
}
