import React, { useEffect, useState } from 'react'
import { api } from '../api'
export default function AdminGroupsPage() {
  const [groups, setGroups] = useState([])
  const [message, setMessage] = useState('')
  const [form, setForm] = useState({ name:'', description:'' })
  async function load() {
    const { data } = await api.get('/admin/groups')
    setGroups(data.groups || [])
  }
  useEffect(()=>{ load().catch(err=>setMessage(err?.response?.data?.detail || '请使用管理员账号登录')) },[])
  async function submit(e) {
    e.preventDefault()
    try {
      await api.post('/admin/groups', form)
      setMessage('组创建成功'); setForm({ name:'', description:'' }); load()
    } catch (err) { setMessage(err?.response?.data?.detail || '创建失败') }
  }
  return <>
    <div className="card"><h1>组管理</h1>{message ? <div className="notice">{message}</div> : null}<form onSubmit={submit}><div className="row"><label>组名<input value={form.name} onChange={e=>setForm({...form, name:e.target.value})} /></label><label>描述<input value={form.description} onChange={e=>setForm({...form, description:e.target.value})} /></label></div><button type="submit">创建组</button></form></div>
    <div className="card"><table className="table"><thead><tr><th>ID</th><th>组名</th><th>描述</th></tr></thead><tbody>{groups.map(g=><tr key={g.id}><td>{g.id}</td><td>{g.name}</td><td>{g.description}</td></tr>)}</tbody></table></div>
  </>
}
