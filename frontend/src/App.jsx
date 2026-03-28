import React, { useMemo, useState } from 'react'
import { Link, Route, Routes, useNavigate } from 'react-router-dom'
import { setToken } from './api'
import DashboardPage from './pages/DashboardPage'
import LoginPage from './pages/LoginPage'
import ProjectsPage from './pages/ProjectsPage'
import CasesPage from './pages/CasesPage'
import ScriptPage from './pages/ScriptPage'
import AdminUsersPage from './pages/AdminUsersPage'
import AdminGroupsPage from './pages/AdminGroupsPage'
import AdminPermissionsPage from './pages/AdminPermissionsPage'

export const AuthContext = React.createContext(null)

export default function App() {
  const navigate = useNavigate()
  const [user, setUser] = useState(() => {
    const raw = localStorage.getItem('qa_user')
    return raw ? JSON.parse(raw) : null
  })
  const auth = useMemo(() => ({
    user,
    login(data) {
      setToken(data.access_token)
      setUser(data.user)
      localStorage.setItem('qa_user', JSON.stringify(data.user))
      navigate('/')
    },
    logout() {
      setToken(null)
      setUser(null)
      localStorage.removeItem('qa_user')
      navigate('/login')
    }
  }), [user, navigate])

  return (
    <AuthContext.Provider value={auth}>
      <div className="layout">
        <aside className="sidebar">
          <h2>QA 平台</h2>
          <Link to="/">首页总览</Link>
          <Link to="/projects">接口项目配置</Link>
          <Link to="/cases">接口测试用例</Link>
          <Link to="/script">Python脚本辅助</Link>
          <Link to="/admin/users">用户管理</Link>
          <Link to="/admin/groups">组管理</Link>
          <Link to="/admin/permissions">权限管理</Link>
          <a href="http://127.0.0.1:8080/docs" target="_blank" rel="noreferrer">Swagger 文档</a>
          <div className="userbox">
            <div>{user ? `当前用户：${user.username}` : '未登录'}</div>
            {user ? <button onClick={auth.logout}>退出</button> : <Link to="/login">登录</Link>}
          </div>
        </aside>
        <main className="content">
          <Routes>
            <Route path="/" element={<DashboardPage />} />
            <Route path="/login" element={<LoginPage />} />
            <Route path="/projects" element={<ProjectsPage />} />
            <Route path="/cases" element={<CasesPage />} />
            <Route path="/script" element={<ScriptPage />} />
            <Route path="/admin/users" element={<AdminUsersPage />} />
            <Route path="/admin/groups" element={<AdminGroupsPage />} />
            <Route path="/admin/permissions" element={<AdminPermissionsPage />} />
          </Routes>
        </main>
      </div>
    </AuthContext.Provider>
  )
}
