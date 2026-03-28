import React, { useContext, useState } from 'react'
import { api } from '../api'
import { AuthContext } from '../App'
export default function LoginPage() {
  const auth = useContext(AuthContext)
  const [form, setForm] = useState({ username: 'admin', password: 'admin123' })
  const [error, setError] = useState('')
  async function submit(e) {
    e.preventDefault()
    setError('')
    try {
      const { data } = await api.post('/auth/login', form)
      auth.login(data)
    } catch (err) {
      setError(err?.response?.data?.detail || '登录失败')
    }
  }
  return <div className="card" style={{maxWidth:420}}><h1>登录</h1><form onSubmit={submit}><label>用户名<input value={form.username} onChange={e=>setForm({...form,username:e.target.value})} /></label><label>密码<input type="password" value={form.password} onChange={e=>setForm({...form,password:e.target.value})} /></label>{error ? <div className="notice">{error}</div> : null}<button type="submit">登录</button></form></div>
}
