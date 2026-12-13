
import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { Ticket, User, Lock, ArrowRight, Eye, EyeOff } from 'lucide-react'
import { loginUser } from '../services/api'

function Login() {
  const navigate = useNavigate()

  const [formData, setFormData] = useState({
    username: '',
    password: '',
  })

  const [showPassword, setShowPassword] = useState(false)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)

    try {
      const data = await loginUser(formData)

      localStorage.setItem('access_token', data.access)
      localStorage.setItem('refresh_token', data.refresh)

      navigate('/')
    } catch (err) {
      setError(err.message || 'Invalid username or password.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-[#f5f5fa] px-4 py-10">

      <div className="grid w-full max-w-5xl overflow-hidden rounded-3xl bg-white shadow-xl md:grid-cols-2">

        {/* Left decorative panel */}
        <div className="relative hidden flex-col justify-between overflow-hidden bg-gradient-to-br from-[#21183f] via-violet-800 to-purple-600 p-12 text-white md:flex">

          <div className="relative z-10 flex items-center gap-3">
            <div className="rounded-xl bg-white/15 p-3">
              <Ticket size={26} />
            </div>
            <div>
              <h1 className="text-2xl font-bold">Eventify</h1>
              <p className="text-xs text-violet-200">
                Your moments matter
              </p>
            </div>
          </div>

          <div className="relative z-10">
            <p className="mb-4 text-sm font-semibold uppercase tracking-widest text-violet-200">
              Experiences worth remembering
            </p>

            <h2 className="mb-5 text-4xl font-bold leading-tight">
              Every event is a chance to create a memory.
            </h2>

            <p className="max-w-sm text-sm leading-7 text-violet-100">
              Discover exciting events, connect with people and make
              every moment count. Your next experience starts here.
            </p>
          </div>

          <p className="relative z-10 text-xs text-violet-200">
            © 2026 Eventify. All rights reserved.
          </p>

          <div className="absolute -right-24 -top-20 h-80 w-80 rounded-full border-[50px] border-white/10" />
          <div className="absolute -bottom-32 -left-24 h-80 w-80 rounded-full bg-fuchsia-400/20 blur-3xl" />
        </div>

        {/* Login form */}
        <div className="flex flex-col justify-center px-7 py-12 sm:px-12 md:px-14">

          <div className="mb-8 md:hidden">
            <div className="flex items-center gap-3">
              <div className="rounded-xl bg-violet-700 p-3 text-white">
                <Ticket size={24} />
              </div>
              <h1 className="text-2xl font-bold text-violet-800">
                Eventify
              </h1>
            </div>
          </div>

          <div className="mb-8">
            <p className="mb-3 text-sm font-semibold text-violet-700">
              WELCOME BACK
            </p>

            <h2 className="text-3xl font-bold text-slate-900">
              Sign in to your account
            </h2>

            <p className="mt-3 text-sm leading-6 text-slate-500">
              Enter your credentials to continue exploring amazing events.
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-5">

            {/* Username */}
            <div>
              <label className="mb-2 block text-sm font-semibold text-slate-700">
                Username
              </label>

              <div className="flex items-center gap-3 rounded-xl border border-slate-200 px-4 py-3 transition focus-within:border-violet-500 focus-within:ring-2 focus-within:ring-violet-100">
                <User size={19} className="text-slate-400" />

                <input
                  type="text"
                  name="username"
                  value={formData.username}
                  onChange={handleChange}
                  placeholder="Enter your username"
                  autoComplete="username"
                  required
                  className="w-full bg-transparent text-sm outline-none placeholder:text-slate-400"
                />
              </div>
            </div>

            {/* Password */}
            <div>
              <label className="mb-2 block text-sm font-semibold text-slate-700">
                Password
              </label>

              <div className="flex items-center gap-3 rounded-xl border border-slate-200 px-4 py-3 transition focus-within:border-violet-500 focus-within:ring-2 focus-within:ring-violet-100">
                <Lock size={19} className="text-slate-400" />

                <input
                  type={showPassword ? 'text' : 'password'}
                  name="password"
                  value={formData.password}
                  onChange={handleChange}
                  placeholder="Enter your password"
                  autoComplete="current-password"
                  required
                  className="w-full bg-transparent text-sm outline-none placeholder:text-slate-400"
                />

                <button
                  type="button"
                  onClick={() => setShowPassword(!showPassword)}
                  className="text-slate-400 hover:text-violet-700"
                  aria-label={showPassword ? 'Hide password' : 'Show password'}
                >
                  {showPassword ? <EyeOff size={19} /> : <Eye size={19} />}
                </button>
              </div>
            </div>

            {/* Error message */}
            {error && (
              <div className="rounded-xl border border-red-100 bg-red-50 p-3 text-sm text-red-600">
                {error}
              </div>
            )}

            {/* Submit */}
            <button
              type="submit"
              disabled={loading}
              className="flex w-full items-center justify-center gap-2 rounded-xl bg-violet-700 py-3.5 text-sm font-semibold text-white shadow-lg shadow-violet-200 transition hover:bg-violet-800 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {loading ? 'Signing in...' : 'Sign In'}
              {!loading && <ArrowRight size={18} />}
            </button>

          </form>

          <div className="my-7 border-t border-slate-100" />

          <p className="text-center text-sm text-slate-600">
            Don't have an account?{' '}
            <Link
              to="/auth/register"
              className="font-bold text-violet-700 hover:underline"
            >
              Create an account
            </Link>
          </p>

        </div>
      </div>
    </div>
  )
}

export default Login
