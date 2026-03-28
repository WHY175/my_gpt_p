import React, { useEffect, useState } from 'react'
import { api } from '../api'
export default function ProjectsPage() {
  const [projects, setProjects] = useState([])
  const [message, setMessage] = useState('')
  const [form, setForm] = useState({ name:'', base_url:'', description:'', group_ids:'1,2' })
  async function load() {
    const { data } = await api.get('/testing/projects')
    setProjects(data.projects || [])
  }
  useEffect(()=>{ load().catch(()=>setMessage('请先登录，或检查权限')) },[])
  async function submit(e) {
    e.preventDefault()
    try {
      await api.post('/testing/projects', { ...form, group_ids: form.group_ids.split(',').map(v=>Number(v.trim())).filter(Boolean) })
      setMessage('项目创建成功'); setForm({ name:'', base_url:'', description:'', group_ids:'1,2' }); load()
    } catch (err) { setMessage(err?.response?.data?.detail || '创建失败') }
  }
  return <>
    <div className="card"><h1>接口项目配置</h1>{message ? <div className="notice">{message}</div> : null}<form onSubmit={submit}><div className="row"><label>项目名<input value={form.name} onChange={e=>setForm({...form,name:e.target.value})} /></label><label>基础地址<input value={form.base_url} onChange={e=>setForm({...form,base_url:e.target.value})} /></label></div><label>描述<input value={form.description} onChange={e=>setForm({...form,description:e.target.value})} /></label><label>组ID列表<input value={form.group_ids} onChange={e=>setForm({...form,group_ids:e.target.value})} /></label><button type="submit">创建项目</button></form></div>
    <div className="card"><h3>项目列表</h3><table className="table"><thead><tr><th>ID</th><th>名称</th><th>Base URL</th><th>描述</th></tr></thead><tbody>{projects.map(p=><tr key={p.id}><td>{p.id}</td><td>{p.name}</td><td>{p.base_url}</td><td>{p.description}</td></tr>)}</tbody></table></div>
  </>
}
