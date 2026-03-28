import React, { useEffect, useState } from 'react'
import { api } from '../api'
export default function CasesPage() {
  const [cases, setCases] = useState([])
  const [message, setMessage] = useState('')
  const [form, setForm] = useState({ project_id:1, name:'', method:'GET', path:'/get', headers_json:'{}', body_json:'{}', expected_status:200, group_ids:'1,2' })
  async function load() {
    const { data } = await api.get('/testing/cases')
    setCases(data.cases || [])
  }
  useEffect(()=>{ load().catch(()=>setMessage('请先登录，或检查权限')) },[])
  async function submit(e) {
    e.preventDefault()
    try {
      await api.post('/testing/cases', { ...form, project_id:Number(form.project_id), expected_status:Number(form.expected_status), group_ids: form.group_ids.split(',').map(v=>Number(v.trim())).filter(Boolean) })
      setMessage('用例创建成功'); load()
    } catch (err) { setMessage(err?.response?.data?.detail || '创建失败') }
  }
  return <>
    <div className="card"><h1>接口测试用例配置</h1>{message ? <div className="notice">{message}</div> : null}<form onSubmit={submit}><div className="row"><label>项目ID<input value={form.project_id} onChange={e=>setForm({...form,project_id:e.target.value})} /></label><label>用例名称<input value={form.name} onChange={e=>setForm({...form,name:e.target.value})} /></label></div><div className="row"><label>Method<select value={form.method} onChange={e=>setForm({...form,method:e.target.value})}><option>GET</option><option>POST</option><option>PUT</option><option>DELETE</option></select></label><label>Path<input value={form.path} onChange={e=>setForm({...form,path:e.target.value})} /></label></div><label>Headers JSON<textarea rows="4" value={form.headers_json} onChange={e=>setForm({...form,headers_json:e.target.value})} /></label><label>Body JSON<textarea rows="4" value={form.body_json} onChange={e=>setForm({...form,body_json:e.target.value})} /></label><div className="row"><label>预期状态码<input value={form.expected_status} onChange={e=>setForm({...form,expected_status:e.target.value})} /></label><label>组ID列表<input value={form.group_ids} onChange={e=>setForm({...form,group_ids:e.target.value})} /></label></div><button type="submit">创建用例</button></form></div>
    <div className="card"><h3>用例列表</h3><table className="table"><thead><tr><th>ID</th><th>项目</th><th>名称</th><th>Method</th><th>Path</th><th>预期</th></tr></thead><tbody>{cases.map(c=><tr key={c.id}><td>{c.id}</td><td>{c.project_name}</td><td>{c.name}</td><td>{c.method}</td><td>{c.path}</td><td>{c.expected_status}</td></tr>)}</tbody></table></div>
  </>
}
