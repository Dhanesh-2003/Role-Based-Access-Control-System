import axios from 'axios'
import { ACCESS_TOKEN } from './constant'



const Api_url = "http://127.0.0.1:8000/api/" 

const api = axios.create(
    {
        baseURL:Api_url,
    }
)

api.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem(ACCESS_TOKEN)
        if (token){
            config.headers.Authorization = `Bearer ${token}`
        }
        return config 

    },
    (error) =>{
        return Promise.reject(error)
        
    }
)
export default api