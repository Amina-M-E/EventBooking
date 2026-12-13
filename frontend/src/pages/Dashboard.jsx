
import { useState, useEffect } from 'react'
import {
  Search,
  LayoutDashboard,
  Ticket,
  CalendarDays,
  Settings,
  LogOut,
  MapPin,
  Clock,
  ArrowRight,
  Menu,
  X,
  Sparkles,
} from 'lucide-react'

import { getEvents, bookTickets } from '../services/api'
import '../App.css'

function Dashboard({ onLogout }) {
  // Dashboard state
  const [events, setEvents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const [mobileMenu, setMobileMenu] = useState(false)
  const [activeMenu, setActiveMenu] = useState('Discover')
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('All Events')

  // Booking state
  const [selectedEvent, setSelectedEvent] = useState(null)
  const [ticketCount, setTicketCount] = useState(1)
  const [bookingLoading, setBookingLoading] = useState(false)
  const [bookingError, setBookingError] = useState('')
  const [bookingSuccess, setBookingSuccess] = useState('')

  // Fetch events from Django backend
  useEffect(() => {
    const fetchEvents = async () => {
      try {
        const data = await getEvents()

        const eventList = Array.isArray(data)
          ? data
          : Array.isArray(data?.results)
            ? data.results
            : Array.isArray(data?.data)
              ? data.data
              : []

        setEvents(eventList)
      } catch (err) {
        setError(err.message || 'Unable to load events.')
      } finally {
        setLoading(false)
      }
    }

    fetchEvents()
  }, [])

  // Generate categories
  const categories = [
    'All Events',
    ...new Set(events.map((event) => event.category).filter(Boolean)),
  ]

  // Search and category filtering
  const filteredEvents = events.filter((event) => {
    const searchText = search.toLowerCase()

    const matchesSearch =
      (event.name || '').toLowerCase().includes(searchText) ||
      (event.venue || '').toLowerCase().includes(searchText)

    const matchesCategory =
      category === 'All Events' || event.category === category

    return matchesSearch && matchesCategory
  })

  // Format event date
  const formatDate = (date) => {
    if (!date) return 'Date not available'

    const parsedDate = new Date(date)

    if (Number.isNaN(parsedDate.getTime())) {
      return date
    }

    return parsedDate.toLocaleString('en-IN', {
      day: 'numeric',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  // Close booking popup
  const closeBookingPopup = () => {
    if (bookingLoading) return

    setSelectedEvent(null)
    setTicketCount(1)
    setBookingError('')
    setBookingSuccess('')
  }

  // Book tickets
  const handleBooking = async () => {
    setBookingError('')
    setBookingSuccess('')

    if (!selectedEvent) return

    if (
      !Number.isInteger(ticketCount) ||
      ticketCount < 1 ||
      ticketCount > selectedEvent.available_seats
    ) {
      setBookingError('Please select a valid number of tickets.')
      return
    }

    setBookingLoading(true)

    try {
      await bookTickets(selectedEvent.id, ticketCount)

      setBookingSuccess(
        'Your tickets have been booked successfully!'
      )

      // Refresh events to update available seats
      const updatedEvents = await getEvents()

      const eventList = Array.isArray(updatedEvents)
        ? updatedEvents
        : Array.isArray(updatedEvents?.results)
          ? updatedEvents.results
          : Array.isArray(updatedEvents?.data)
            ? updatedEvents.data
            : []

      setEvents(eventList)

      // Close popup after success
      setTimeout(() => {
        setSelectedEvent(null)
        setTicketCount(1)
        setBookingSuccess('')
      }, 1500)

    } catch (err) {
      setBookingError(
        err.message || 'Booking failed. Please try again.'
      )
    } finally {
      setBookingLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-[#f5f5fa] text-slate-800">

      {/* Mobile menu button */}
      <button
        onClick={() => setMobileMenu(!mobileMenu)}
        className="fixed left-4 top-4 z-50 rounded-xl bg-[#17152d] p-3 text-white lg:hidden"
      >
        {mobileMenu ? <X size={20} /> : <Menu size={20} />}
      </button>

      {/* Sidebar */}
      <aside
        className={`fixed inset-y-0 left-0 z-40 flex w-64 flex-col bg-[#17152d] px-6 py-8 text-white transition-transform duration-300 lg:translate-x-0 ${
          mobileMenu ? 'translate-x-0' : '-translate-x-full'
        }`}
      >
        <div className="mb-12 flex items-center gap-3">
          <div className="rounded-xl bg-violet-600 p-3">
            <Ticket size={23} />
          </div>

          <div>
            <h1 className="text-xl font-bold tracking-wide">
              Eventify
            </h1>
            <p className="text-xs text-slate-400">
              Your moments matter
            </p>
          </div>
        </div>

        <p className="mb-4 text-xs font-semibold uppercase tracking-widest text-slate-500">
          Menu
        </p>

        <nav className="space-y-2">
          {[
            { name: 'Discover', icon: LayoutDashboard },
            { name: 'My Bookings', icon: Ticket },
            { name: 'Admin', icon: Settings },
          ].map((item) => {
            const Icon = item.icon

            return (
              <button
                key={item.name}
                onClick={() => {
                  setActiveMenu(item.name)
                  setMobileMenu(false)
                }}
                className={`flex w-full items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium transition ${
                  activeMenu === item.name
                    ? 'bg-violet-600 text-white shadow-lg shadow-violet-950/30'
                    : 'text-slate-400 hover:bg-white/10 hover:text-white'
                }`}
              >
                <Icon size={19} />
                {item.name}
              </button>
            )
          })}
        </nav>

        <div className="mt-auto rounded-2xl border border-white/10 bg-white/5 p-4">
          <div className="mb-2 flex items-center gap-2 text-violet-300">
            <Sparkles size={18} />
            <span className="text-sm font-semibold">
              Discover more
            </span>
          </div>

          <p className="text-xs leading-5 text-slate-400">
            Find experiences, meet people and create unforgettable memories.
          </p>
        </div>

        <button
          onClick={onLogout}
          className="mt-6 flex items-center gap-3 px-4 py-3 text-sm text-slate-400 hover:text-white"
        >
          <LogOut size={18} />
          Logout
        </button>
      </aside>

      {/* Main content */}
      <main className="min-h-screen lg:ml-64">

        {/* Header */}
        <header className="flex items-center justify-between border-b border-slate-200 bg-white px-6 py-5 pl-20 lg:px-10">
          <div>
            <p className="text-sm text-slate-500">
              Welcome back!
            </p>
            <h2 className="text-xl font-bold text-slate-900">
              Discover Events
            </h2>
          </div>

          <div className="hidden items-center gap-3 sm:flex">
            <div className="flex h-11 w-11 items-center justify-center rounded-full bg-violet-100 font-bold text-violet-700">
              U
            </div>

            <div>
              <p className="text-sm font-semibold">Event User</p>
              <p className="text-xs text-slate-500">Member</p>
            </div>
          </div>
        </header>

        <div className="mx-auto max-w-7xl px-6 py-8 lg:px-10">

          {/* Hero section */}
          <section className="relative mb-10 overflow-hidden rounded-3xl bg-gradient-to-r from-[#29204d] via-violet-800 to-purple-600 px-8 py-10 text-white md:px-12 md:py-14">
            <div className="relative z-10 max-w-xl">
              <span className="mb-5 inline-flex items-center gap-2 rounded-full bg-white/15 px-4 py-2 text-xs font-medium">
                <Sparkles size={14} />
                EXPERIENCES WORTH REMEMBERING
              </span>

              <h2 className="mb-4 text-3xl font-bold leading-tight md:text-5xl">
                Find your next <br />
                unforgettable moment.
              </h2>

              <p className="mb-7 max-w-md text-sm leading-6 text-violet-100 md:text-base">
                Explore exciting events, discover new experiences and book
                your tickets with ease.
              </p>

              <button
                onClick={() =>
                  document
                    .getElementById('events')
                    ?.scrollIntoView({ behavior: 'smooth' })
                }
                className="flex items-center gap-2 rounded-xl bg-white px-6 py-3 text-sm font-bold text-violet-800 transition hover:bg-violet-100"
              >
                Explore events <ArrowRight size={17} />
              </button>
            </div>

            <div className="pointer-events-none absolute -right-16 -top-24 h-80 w-80 rounded-full border-[45px] border-white/10" />
            <div className="pointer-events-none absolute -bottom-32 right-32 h-72 w-72 rounded-full bg-fuchsia-400/20 blur-3xl" />
          </section>

          {/* Search */}
          <section className="mb-9">
            <h3 className="mb-4 text-lg font-bold">
              Find an event
            </h3>

            <div className="flex items-center gap-3 rounded-2xl border border-slate-200 bg-white px-5 py-4 shadow-sm focus-within:border-violet-400">
              <Search className="text-slate-400" size={21} />

              <input
                type="text"
                placeholder="Search events or venues..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                className="w-full bg-transparent text-sm outline-none placeholder:text-slate-400"
              />
            </div>
          </section>

          {/* Upcoming Events */}
          <section id="events">
            <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
              <div>
                <h3 className="text-xl font-bold">
                  Upcoming Events
                </h3>
                <p className="mt-1 text-sm text-slate-500">
                  Explore experiences waiting for you.
                </p>
              </div>

              <span className="rounded-full bg-violet-100 px-4 py-2 text-xs font-semibold text-violet-700">
                {filteredEvents.length} Events
              </span>
            </div>

            {/* Category filters */}
            <div className="mb-7 flex flex-wrap gap-2">
              {categories.map((item) => (
                <button
                  key={item}
                  onClick={() => setCategory(item)}
                  className={`rounded-full px-5 py-2.5 text-sm font-medium transition ${
                    category === item
                      ? 'bg-violet-700 text-white shadow-md shadow-violet-200'
                      : 'border border-slate-200 bg-white text-slate-600 hover:border-violet-300 hover:text-violet-700'
                  }`}
                >
                  {item}
                </button>
              ))}
            </div>

            {/* Loading state */}
            {loading && (
              <div className="rounded-2xl bg-white p-10 text-center">
                <p className="font-semibold text-violet-700">
                  Loading events...
                </p>
              </div>
            )}

            {/* Error state */}
            {!loading && error && (
              <div className="rounded-2xl bg-red-50 p-6 text-center text-red-700">
                <p className="font-semibold">
                  Unable to load events
                </p>
                <p className="mt-2 text-sm">{error}</p>
              </div>
            )}

            {/* Event cards */}
            {!loading && !error && (
              <>
                <div className="grid gap-6 sm:grid-cols-2 xl:grid-cols-3">
                  {filteredEvents.map((event) => (
                    <article
                      key={event.id}
                      className="group overflow-hidden rounded-2xl border border-slate-100 bg-white shadow-sm transition duration-300 hover:-translate-y-1 hover:shadow-xl"
                    >
                      <div className="relative h-48 overflow-hidden">
                        <img
                          src="https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=800"
                          alt={event.name}
                          className="h-full w-full object-cover"
                        />

                        <span className="absolute left-4 top-4 rounded-full bg-white/95 px-3 py-1.5 text-xs font-semibold text-violet-700">
                          {event.category}
                        </span>
                      </div>

                      <div className="p-5">
                        <h4 className="mb-3 text-lg font-bold text-slate-900">
                          {event.name}
                        </h4>

                        <div className="mb-2 flex items-center gap-2 text-sm text-slate-500">
                          <CalendarDays size={16} className="text-violet-600" />
                          {formatDate(event.date)}
                        </div>

                        <div className="mb-2 flex items-center gap-2 text-sm text-slate-500">
                          <MapPin size={16} className="text-violet-600" />
                          {event.venue}
                        </div>

                        <div className="mb-5 flex items-center gap-2 text-sm text-slate-500">
                          <Clock size={16} className="text-violet-600" />
                          {event.available_seats} seats available
                        </div>

                        <div className="flex items-center justify-between border-t border-slate-100 pt-4">
                          <div>
                            <p className="text-xs text-slate-400">
                              Starting from
                            </p>

                            <p className="text-xl font-bold text-slate-900">
                              ₹{event.ticket_price}
                            </p>
                          </div>

                          <button
                            disabled={
                              event.available_seats <= 0 ||
                              new Date(event.date) <= new Date()
                            }
                            onClick={() => {
                              setSelectedEvent(event)
                              setTicketCount(1)
                              setBookingError('')
                              setBookingSuccess('')
                            }}
                            className="flex items-center gap-2 rounded-xl bg-violet-700 px-4 py-3 text-sm font-semibold text-white transition hover:bg-violet-800 disabled:cursor-not-allowed disabled:bg-slate-300"
                          >
                            Book now <ArrowRight size={16} />
                          </button>
                        </div>
                      </div>
                    </article>
                  ))}
                </div>

                {/* No events found */}
                {filteredEvents.length === 0 && (
                  <div className="rounded-2xl bg-white p-10 text-center">
                    <Search size={30} className="mx-auto mb-3 text-slate-400" />
                    <p className="font-semibold">No events found</p>
                    <p className="mt-1 text-sm text-slate-500">
                      Try a different search or category.
                    </p>
                  </div>
                )}
              </>
            )}
          </section>

          <footer className="mt-14 border-t border-slate-200 py-6 text-center text-xs text-slate-400">
            © 2026 Eventify. Made for memorable experiences.
          </footer>
        </div>
      </main>

      {/* ================= BOOKING POPUP ================= */}
      {selectedEvent && (
        <div
          className="fixed inset-0 z-[100] flex items-center justify-center bg-black/60 p-4"
          onClick={closeBookingPopup}
        >
          <div
            className="w-full max-w-md rounded-3xl bg-white p-7 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Popup heading */}
            <div className="mb-6 flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-violet-600">
                  EVENT BOOKING
                </p>
                <h2 className="mt-1 text-2xl font-bold text-slate-900">
                  Book your tickets
                </h2>
              </div>

              <button
                onClick={closeBookingPopup}
                disabled={bookingLoading}
                className="rounded-full bg-slate-100 p-2 text-slate-600 hover:bg-slate-200 disabled:opacity-50"
              >
                <X size={20} />
              </button>
            </div>

            {/* Selected event details */}
            <div className="mb-6 rounded-2xl bg-violet-50 p-4">
              <h3 className="text-lg font-bold text-slate-900">
                {selectedEvent.name}
              </h3>

              <p className="mt-2 flex items-center gap-2 text-sm text-slate-600">
                <MapPin size={16} />
                {selectedEvent.venue}
              </p>

              <p className="mt-2 text-sm text-slate-600">
                {selectedEvent.available_seats} seats available
              </p>
            </div>

            {/* Ticket quantity */}
            <label className="mb-2 block text-sm font-semibold text-slate-700">
              Number of tickets
            </label>

            <input
              type="number"
              min="1"
              max={selectedEvent.available_seats}
              value={ticketCount}
              disabled={bookingLoading || Boolean(bookingSuccess)}
              onChange={(e) => {
                setTicketCount(
                  e.target.value === '' ? 0 : Number(e.target.value)
                )
                setBookingError('')
              }}
              className="w-full rounded-xl border border-slate-300 px-4 py-3 outline-none focus:border-violet-500 focus:ring-2 focus:ring-violet-100"
            />

            {/* Price summary */}
            <div className="mt-5 space-y-3 rounded-2xl bg-slate-50 p-4">
              <div className="flex justify-between text-sm text-slate-600">
                <span>Price per ticket</span>
                <span>₹{selectedEvent.ticket_price}</span>
              </div>

              <div className="flex justify-between text-sm text-slate-600">
                <span>Tickets</span>
                <span>{ticketCount}</span>
              </div>

              <div className="border-t border-slate-200 pt-3">
                <div className="flex justify-between text-lg font-bold text-slate-900">
                  <span>Total amount</span>
                  <span>
                    ₹{(
                      Number(selectedEvent.ticket_price) *
                      (Number.isInteger(ticketCount) ? ticketCount : 0)
                    ).toFixed(2)}
                  </span>
                </div>
              </div>
            </div>

            {/* Error message */}
            {bookingError && (
              <div className="mt-4 rounded-xl bg-red-50 p-3 text-sm text-red-700">
                {bookingError}
              </div>
            )}

            {/* Success message */}
            {bookingSuccess && (
              <div className="mt-4 rounded-xl bg-green-50 p-3 text-sm text-green-700">
                {bookingSuccess}
              </div>
            )}

            {/* Confirm booking */}
            <button
              onClick={handleBooking}
              disabled={bookingLoading || Boolean(bookingSuccess)}
              className="mt-6 flex w-full items-center justify-center gap-2 rounded-xl bg-violet-700 px-5 py-4 font-semibold text-white transition hover:bg-violet-800 disabled:cursor-not-allowed disabled:bg-slate-400"
            >
              {bookingLoading
                ? 'Booking...'
                : bookingSuccess
                  ? 'Booking successful!'
                  : 'Confirm Booking'}
            </button>

            <p className="mt-4 text-center text-xs text-slate-400">
              Please verify your ticket quantity before confirming.
            </p>
          </div>
        </div>
      )}
    </div>
  )
}

export default Dashboard
