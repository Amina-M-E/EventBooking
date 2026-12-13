
import { useEffect, useState } from 'react'
import {
  Routes,
  Route,
  Navigate,
  useNavigate
} from 'react-router-dom'

import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import AdminDashboard from './pages/AdminDashboard'

import { getCurrentUser } from './services/api'

function App() {
  const navigate = useNavigate()

  const [currentUser, setCurrentUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem('access_token')

    if (!token) {
      setLoading(false)
      return
    }

    const fetchUser = async () => {
      try {
        const user = await getCurrentUser()
        setCurrentUser(user)
      } catch (error) {
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        setCurrentUser(null)
        navigate('/auth/login/', { replace: true })
      } finally {
        setLoading(false)
      }
    }

    fetchUser()
  }, [navigate])

  const handleLogout = () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    setCurrentUser(null)

    navigate('/auth/login/', { replace: true })
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        Loading...
      </div>
    )
  }

  return (
    <Routes>
      <Route
        path="/"
        element={
          !currentUser
            ? <Navigate to="/auth/login/" replace />
            : currentUser.is_staff
              ? <Navigate to="/admin" replace />
              : <Dashboard onLogout={handleLogout} />
        }
      />

      <Route
        path="/admin"
        element={
          !currentUser
            ? <Navigate to="/auth/login/" replace />
            : currentUser.is_staff
              ? <AdminDashboard onLogout={handleLogout} />
              : <Navigate to="/" replace />
        }
      />

      <Route
        path="/auth/login/"
        element={
          currentUser
            ? <Navigate to={currentUser.is_staff ? "/admin" : "/"} replace />
            : <Login />
        }
      />

      <Route
        path="/auth/register/"
        element={<Register />}
      />

      <Route
        path="*"
        element={<Navigate to="/" replace />}
      />
    </Routes>
  )
}

export default App
