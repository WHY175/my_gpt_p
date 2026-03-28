import React, { useEffect, useState } from 'react'
import { api } from '../api'
export default function AdminPermissionsPage() {
  const [permissions, setPermissions] = useState([])
  const [message, setMessage] = useState('')
  useEffect(()=>{
    api.get('/admin/permissions').then(({data})=>setPermissions(data.permissions || [])).catch(err=>setMessage(err?.response?.data?.detail || '请使用管理员账号登录'))
  },[])
  return <div className="card"><h1>权限管理</h1>{message ? <div className="notice">{message}</div> : null}<table className="table"><thead><tr><th>ID</th><th>权限编码</th><th>描述</th></tr></thead><tbody>{permissions.map(p=><tr key={p.id}><td>{p.id}</td><td>{p.code}</td><td>{p.description}</td></tr>)}</tbody></table></div>
}
