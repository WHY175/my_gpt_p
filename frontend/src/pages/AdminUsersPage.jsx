import React, { useEffect, useState } from 'react'
import { api } from '../api'
export default function AdminUsersPage() {
  const [users, setUsers] = useState([])
  const [message, setMessage] = useState('')
  const [form, setForm] = useState({ username:'', password:'', role:'user', group_ids:'1,2' })
  async function load() {
    const { data } = await api.get('/admin/users')
    setUsers(data.users || [])
  }
  useEffect(()=>{ load().catch(err=>setMessage(err?.response?.data?.detail || '请使用管理员账号登录')) },[])
  async function submit(e) {
    e.preventDefault()
    try {
      await api.post('/admin/users', { ...form, group_ids: form.group_ids.split(',').map(v=>Number(v.trim())).filter(Boolean) })
      setMessage('用户创建成功'); setForm({ username:'', password:'', role:'user', group_ids:'1,2' }); load()
    } catch (err) { setMessage(err?.response?.data?.detail || '创建失败') }
  }
  return <>
    <div className="card"><h1>用户管理</h1>{message ? <div className="notice">{message}</div> : null}<form onSubmit={submit}><div className="row"><label>用户名<input value={form.username} onChange={e=>setForm({...form, username:e.target.value})} /></label><label>密码<input value={form.password} onChange={e=>setForm({...form, password:e.target.value})} /></label></div><div className="row"><label>角色<select value={form.role} onChange={e=>setForm({...form, role:e.target.value})}><option value="user">user</option><option value="admin">admin</option></select></label><label>组ID列表<input value={form.group_ids} onChange={e=>setForm({...form, group_ids:e.target.value})} /></label></div><button type="submit">创建用户</button></form></div>
    <div className="card"><table className="table"><thead><tr><th>ID</th><th>用户名</th><th>角色</th><th>组</th></tr></thead><tbody>{users.map(u=><tr key={u.id}><td>{u.id}</td><td>{u.username}</td><td>{u.role}</td><td>{(u.groups||[]).join(', ')}</td></tr>)}</tbody></table></div>
  </>
}
