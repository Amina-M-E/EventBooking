
import { useEffect, useState } from 'react'

import {
  getEvents,
  createEvent,
  updateEvent,
  deleteEvent,
  addEventSeats,
  reduceEventSeats,
} from '../services/api'
const getCurrentLocalDateTime = () => {
  const now = new Date()
  now.setMinutes(now.getMinutes() - now.getTimezoneOffset())
  return now.toISOString().slice(0, 16)
}
const emptyForm = {
  event_code: '',
  name: '',
  venue: '',
  category: '',
  available_seats: '',
  date: '',
  ticket_price: '',
}

function AdminDashboard({ onLogout }) {
  const [events, setEvents] = useState([])
  const [form, setForm] = useState(emptyForm)
  const [editingId, setEditingId] = useState(null)
  const [seatInputs, setSeatInputs] = useState({})
  const [loading, setLoading] = useState(true)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  // LOAD EVENTS
  const loadEvents = async () => {
    try {
      setLoading(true)
      const data = await getEvents()
      setEvents(Array.isArray(data) ? data : data.results || [])
    } catch (err) {
      setError(err.message || 'Could not load events.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadEvents()
  }, [])

  // HANDLE FORM INPUTS
  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    })
  }

  // CREATE OR UPDATE EVENT
  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setMessage('')

    const eventData = {
      ...form,
      available_seats: Number(form.available_seats),
      ticket_price: Number(form.ticket_price),
    }

    try {
      if (editingId) {
        await updateEvent(editingId, eventData)
        setMessage('Event updated successfully!')
      } else {
        await createEvent(eventData)
        setMessage('Event created successfully!')
      }

      setForm(emptyForm)
      setEditingId(null)
      await loadEvents()
    } catch (err) {
      setError(err.message || 'Could not save event.')
    }
  }

  // EDIT EVENT
  const handleEdit = (event) => {
    setEditingId(event.id)

    setForm({
      event_code: event.event_code,
      name: event.name,
      venue: event.venue,
      category: event.category,
      available_seats: event.available_seats,
      date: event.date.slice(0, 16),
      ticket_price: event.ticket_price,
    })

    setMessage('')
    setError('')
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  // DELETE EVENT
  const handleDelete = async (eventId) => {
    if (!window.confirm('Are you sure you want to delete this event?')) {
      return
    }

    try {
      await deleteEvent(eventId)
      setMessage('Event deleted successfully!')
      setError('')
      await loadEvents()
    } catch (err) {
      setError(err.message || 'Could not delete event.')
    }
  }

  // ADD SEATS
  const handleAddSeats = async (eventId) => {
    const seats = Number(seatInputs[eventId])

    if (!Number.isInteger(seats) || seats <= 0) {
      setError('Enter a valid positive whole number of seats.')
      return
    }

    try {
      await addEventSeats(eventId, seats)

      setMessage('Seats added successfully!')
      setError('')

      setSeatInputs({
        ...seatInputs,
        [eventId]: '',
      })

      await loadEvents()
    } catch (err) {
      setError(err.message || 'Could not add seats.')
    }
  }

  // REDUCE SEATS
  const handleReduceSeats = async (eventId) => {
    const seats = Number(seatInputs[eventId])

    if (!Number.isInteger(seats) || seats <= 0) {
      setError('Enter a valid positive number of seats.')
      return
    }

    try {
      await reduceEventSeats(eventId, seats)

      setMessage(`${seats} available seats reduced successfully!`)
      setError('')

      setSeatInputs({
        ...seatInputs,
        [eventId]: '',
      })

      await loadEvents()
    } catch (err) {
      setError(err.message || 'Could not reduce seats.')
    }
  }

  // CANCEL EDIT
  const cancelEdit = () => {
    setEditingId(null)
    setForm(emptyForm)
    setError('')
    setMessage('')
  }

  return (
    <div className="min-h-screen bg-[#f5f5fa] p-6 md:p-10">
      <div className="max-w-6xl mx-auto">

        {/* HEADER */}
        <header className="flex flex-wrap justify-between items-center gap-4 mb-8">
          <div>
            <p className="text-purple-600 font-semibold">
              EVENTIFY ADMIN
            </p>

            <h1 className="text-3xl font-bold text-slate-800">
              Event Management
            </h1>

            <p className="text-slate-500 mt-1">
              Create and manage your events.
            </p>
          </div>

          <button
            onClick={onLogout}
            className="bg-red-500 hover:bg-red-600 text-white px-5 py-2 rounded-lg"
          >
            Logout
          </button>
        </header>

        {/* SUCCESS MESSAGE */}
        {message && (
          <div className="bg-green-100 text-green-700 p-3 rounded-lg mb-4">
            {message}
          </div>
        )}

        {/* ERROR MESSAGE */}
        {error && (
          <div className="bg-red-100 text-red-700 p-3 rounded-lg mb-4">
            {error}
          </div>
        )}

        {/* CREATE / UPDATE EVENT FORM */}
        <section className="bg-white rounded-2xl shadow p-6 mb-8">
          <h2 className="text-xl font-bold mb-5">
            {editingId ? 'Update Event' : 'Create New Event'}
          </h2>

          <form onSubmit={handleSubmit}>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">

              <input
                name="event_code"
                placeholder="Event code"
                value={form.event_code}
                onChange={handleChange}
                required
                className="border p-3 rounded-lg"
              />

              <input
                name="name"
                placeholder="Event name"
                value={form.name}
                onChange={handleChange}
                required
                className="border p-3 rounded-lg"
              />

              <input
                name="venue"
                placeholder="Venue"
                value={form.venue}
                onChange={handleChange}
                required
                className="border p-3 rounded-lg"
              />

              <input
                name="category"
                placeholder="Category (Music, Sports, etc.)"
                value={form.category}
                onChange={handleChange}
                required
                className="border p-3 rounded-lg"
              />

              <input
                type="number"
                name="available_seats"
                placeholder="Available seats"
                value={form.available_seats}
                onChange={handleChange}
                min="0"
                required
                className="border p-3 rounded-lg"
              />

              <input
                type="number"
                name="ticket_price"
                placeholder="Ticket price"
                value={form.ticket_price}
                onChange={handleChange}
                min="0"
                step="0.01"
                required
                className="border p-3 rounded-lg"
              />

              <div className="md:col-span-2">
                <label className="block text-sm text-slate-600 mb-2">
                  Event date and time
                </label>

                <input
                    type="datetime-local"
                    name="date"
                    value={form.date}
                    onChange={handleChange}
                    min={getCurrentLocalDateTime()}
                    required
                    className="border p-3 rounded-lg w-full"
                    />
              </div>
            </div>

            <div className="flex flex-wrap gap-3 mt-5">
              <button
                type="submit"
                className="bg-purple-600 hover:bg-purple-700 text-white px-6 py-3 rounded-lg"
              >
                {editingId ? 'Save Changes' : 'Create Event'}
              </button>

              {editingId && (
                <button
                  type="button"
                  onClick={cancelEdit}
                  className="bg-slate-200 text-slate-700 px-6 py-3 rounded-lg"
                >
                  Cancel Edit
                </button>
              )}
            </div>
          </form>
        </section>

        {/* EVENT LIST */}
        <section>
          <div className="flex justify-between items-center mb-5">
            <h2 className="text-xl font-bold text-slate-800">
              Manage Events
            </h2>

            <button
              onClick={loadEvents}
              className="text-purple-600 font-semibold"
            >
              Refresh
            </button>
          </div>

          {loading ? (
            <p>Loading events...</p>
          ) : events.length === 0 ? (
            <div className="bg-white p-8 rounded-xl text-center text-slate-500">
              No events have been created yet. Use the form above to add your first event.
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-5">

              {events.map((event) => (
                <article
                  key={event.id}
                  className="bg-white p-6 rounded-xl shadow"
                >

                  {/* EVENT DETAILS */}
                  <div className="flex justify-between gap-3">
                    <div>
                      <h3 className="text-lg font-bold text-slate-800">
                        {event.name}
                      </h3>

                      <p className="text-sm text-slate-500">
                        {event.event_code}
                      </p>
                    </div>

                    <span className="text-purple-700 font-semibold">
                      ₹{event.ticket_price}
                    </span>
                  </div>

                  <div className="text-sm text-slate-600 space-y-1 mt-4">
                    <p>Venue: {event.venue}</p>

                    <p>Category: {event.category}</p>

                    <p>
                      Date: {new Date(event.date).toLocaleString()}
                    </p>

                    <p>
                      Available seats: {event.available_seats}
                    </p>
                  </div>

                  {/* EDIT AND DELETE */}
                  <div className="flex flex-wrap gap-2 mt-5">
                    <button
                      onClick={() => handleEdit(event)}
                      className="bg-blue-100 text-blue-700 px-4 py-2 rounded-lg"
                    >
                      Edit
                    </button>

                    <button
                      onClick={() => handleDelete(event.id)}
                      className="bg-red-100 text-red-700 px-4 py-2 rounded-lg"
                    >
                      Delete
                    </button>
                  </div>

                  {/* SEAT MANAGEMENT */}
                  <div className="border-t mt-5 pt-4">
                    <label className="text-sm font-semibold">
                      Manage Available Seats
                    </label>

                    <p className="text-sm text-slate-500 mt-1">
                      Current available seats: {event.available_seats}
                    </p>

                    <input
                      type="number"
                      min="1"
                      placeholder="Enter number of seats"
                      value={seatInputs[event.id] || ''}
                      onChange={(e) =>
                        setSeatInputs({
                          ...seatInputs,
                          [event.id]: e.target.value,
                        })
                      }
                      className="border p-2 rounded-lg w-full mt-3"
                    />

                    <div className="flex flex-wrap gap-2 mt-3">
                      <button
                        type="button"
                        onClick={() => handleAddSeats(event.id)}
                        className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-lg"
                      >
                        + Add Seats
                      </button>

                      <button
                        type="button"
                        onClick={() => handleReduceSeats(event.id)}
                        className="bg-orange-600 hover:bg-orange-700 text-white px-4 py-2 rounded-lg"
                      >
                        − Reduce Seats
                      </button>
                    </div>
                  </div>

                </article>
              ))}

            </div>
          )}
        </section>

      </div>
    </div>
  )
}

export default AdminDashboard
