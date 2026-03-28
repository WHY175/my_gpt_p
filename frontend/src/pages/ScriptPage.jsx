import React, { useState } from 'react'
import { api } from '../api'
export default function ScriptPage() {
  const [script, setScript] = useState("print('hello qa platform')")
  const [result, setResult] = useState(null)
  const [message, setMessage] = useState('')
  async function run() {
    try {
      const { data } = await api.post('/testing/script/run', { script })
      setResult(data); setMessage('执行完成')
    } catch (err) { setMessage(err?.response?.data?.detail || '执行失败') }
  }
  return <>
    <div className="card"><h1>Python 脚本辅助</h1>{message ? <div className="notice">{message}</div> : null}<textarea rows="16" value={script} onChange={e=>setScript(e.target.value)} /><div style={{marginTop:12}}><button onClick={run}>执行脚本</button></div></div>
    <div className="card"><h3>执行结果</h3><pre>{JSON.stringify(result, null, 2)}</pre></div>
  </>
}
