import axios from 'axios'

let HttpRequestHeaders = {
    'Content-Type': 'application/json',
}

const Axios = axios.create({
    baseURL: 'http://localhost:8000/api/',
    headers: HttpRequestHeaders
})

export default Axios;