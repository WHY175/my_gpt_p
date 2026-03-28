import React from 'react'
export default function DashboardPage() {
  return (
    <>
      <div className="card"><h1>自动化测试程序集成平台</h1><p>已加入 RBAC、用户管理、组管理、权限管理与密码哈希。</p></div>
      <div className="grid">
        <div className="card"><h3>接口项目配置</h3><p>维护 API 基础地址、项目描述、分组权限。</p></div>
        <div className="card"><h3>测试用例配置</h3><p>维护请求方法、路径、Header、Body、预期状态码。</p></div>
        <div className="card"><h3>脚本辅助</h3><p>粘贴 Python 脚本并调用后端执行。</p></div>
        <div className="card"><h3>RBAC</h3><p>用户、组、权限分配已支持页面化查看与管理。</p></div>
      </div>
    </>
  )
}
