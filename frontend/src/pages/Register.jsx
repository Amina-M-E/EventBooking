
import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import {
  Ticket,
  User,
  Lock,
  ArrowRight,
  Eye,
  EyeOff,
  CheckCircle,
} from 'lucide-react'
import { registerUser } from '../services/api'

function Register() {
  const navigate = useNavigate()

  const [formData, setFormData] = useState({
    username: '',
    password: '',
    confirmPassword: '',
  })

  const [showPassword, setShowPassword] = useState(false)
  const [showConfirmPassword, setShowConfirmPassword] = useState(false)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  // Update form fields
  const handleChange = (e) => {
    const { name, value } = e.target

    setFormData((previous) => ({
      ...previous,
      [name]: value,
    }))
  }

  // Submit registration form
  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')

    if (!formData.username.trim()) {
      setError('Please enter a username.')
      return
    }

    if (formData.password.length < 8) {
      setError('Password must contain at least 8 characters.')
      return
    }

    if (formData.password !== formData.confirmPassword) {
      setError('Passwords do not match.')
      return
    }

    setLoading(true)

    try {
      // Send only fields accepted by the Django serializer
      await registerUser({
        username: formData.username.trim(),
        password: formData.password,
      })

      // Registration successful
      navigate('/auth/login/', {
        state: { message: 'Account created successfully. Please log in.' },
      })
    } catch (err) {
      setError(err.message || 'Registration failed. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center bg-[#f5f3fa] px-4 py-10">

      <div className="grid w-full max-w-5xl overflow-hidden rounded-3xl bg-white shadow-xl md:grid-cols-2">

        {/* Left branding section */}
        <div className="relative hidden flex-col justify-between overflow-hidden bg-gradient-to-br from-[#29204d] via-violet-800 to-purple-600 p-12 text-white md:flex">

          <div className="relative z-10 flex items-center gap-3">
            <div className="rounded-xl bg-white/15 p-3">
              <Ticket size={25} />
            </div>

            <div>
              <h1 className="text-2xl font-bold">Eventify</h1>
              <p className="text-sm text-violet-200">
                Your moments matter
              </p>
            </div>
          </div>

          <div className="relative z-10">
            <h2 className="mb-5 text-4xl font-bold leading-tight">
              Every great experience starts here.
            </h2>

            <p className="leading-7 text-violet-100">
              Create your account, explore exciting events and
              make unforgettable memories.
            </p>

            <div className="mt-8 space-y-4 text-sm text-violet-100">
              <div className="flex items-center gap-3">
                <CheckCircle size={19} />
                Discover exciting events
              </div>

              <div className="flex items-center gap-3">
                <CheckCircle size={19} />
                Book your tickets easily
              </div>

              <div className="flex items-center gap-3">
                <CheckCircle size={19} />
                Manage all your bookings
              </div>
            </div>
          </div>

          <div className="pointer-events-none absolute -bottom-20 -right-20 h-72 w-72 rounded-full border-[40px] border-white/10" />

          <p className="relative z-10 text-xs text-violet-200">
            © 2026 Eventify
          </p>
        </div>

        {/* Registration form */}
        <div className="flex flex-col justify-center px-7 py-12 sm:px-12 lg:px-16">

          <div className="mb-8">
            <div className="mb-5 inline-flex rounded-xl bg-violet-100 p-3 text-violet-700 md:hidden">
              <Ticket size={25} />
            </div>

            <p className="mb-2 text-sm font-medium text-violet-700">
              Join Eventify
            </p>

            <h2 className="text-3xl font-bold text-slate-900">
              Create account
            </h2>

            <p className="mt-2 text-sm text-slate-500">
              Enter your details to get started.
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
                  placeholder="Choose a username"
                  value={formData.username}
                  onChange={handleChange}
                  autoComplete="username"
                  className="w-full bg-transparent text-sm outline-none"
                  required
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
                  placeholder="Create a password"
                  value={formData.password}
                  onChange={handleChange}
                  autoComplete="new-password"
                  className="w-full bg-transparent text-sm outline-none"
                  required
                />

                <button
                  type="button"
                  onClick={() => setShowPassword(!showPassword)}
                  className="text-slate-400 hover:text-violet-700"
                >
                  {showPassword ? <EyeOff size={19} /> : <Eye size={19} />}
                </button>
              </div>

              <p className="mt-2 text-xs text-slate-400">
                Use at least 8 characters.
              </p>
            </div>

            {/* Confirm password */}
            <div>
              <label className="mb-2 block text-sm font-semibold text-slate-700">
                Confirm Password
              </label>

              <div className="flex items-center gap-3 rounded-xl border border-slate-200 px-4 py-3 transition focus-within:border-violet-500 focus-within:ring-2 focus-within:ring-violet-100">
                <Lock size={19} className="text-slate-400" />

                <input
                  type={showConfirmPassword ? 'text' : 'password'}
                  name="confirmPassword"
                  placeholder="Enter your password again"
                  value={formData.confirmPassword}
                  onChange={handleChange}
                  autoComplete="new-password"
                  className="w-full bg-transparent text-sm outline-none"
                  required
                />

                <button
                  type="button"
                  onClick={() =>
                    setShowConfirmPassword(!showConfirmPassword)
                  }
                  className="text-slate-400 hover:text-violet-700"
                >
                  {showConfirmPassword ? (
                    <EyeOff size={19} />
                  ) : (
                    <Eye size={19} />
                  )}
                </button>
              </div>
            </div>

            {/* Error message */}
            {error && (
              <div className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-600">
                {error}
              </div>
            )}

            {/* Submit */}
            <button
              type="submit"
              disabled={loading}
              className="flex w-full items-center justify-center gap-2 rounded-xl bg-violet-700 px-5 py-3.5 text-sm font-bold text-white transition hover:bg-violet-800 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {loading ? 'Creating account...' : 'Create Account'}
              {!loading && <ArrowRight size={18} />}
            </button>

          </form>

          <p className="mt-8 text-center text-sm text-slate-500">
            Already have an account?{' '}
            <Link
              to="/auth/login/"
              className="font-bold text-violet-700 hover:text-violet-900"
            >
              Login
            </Link>
          </p>

        </div>
      </div>
    </div>
  )
}

export default Register
