
const API_BASE_URL = 'http://127.0.0.1:8000/api'

export async function apiRequest(endpoint, options = {}) {
  
  const token = localStorage.getItem('access_token')

  const headers = {
    'Content-Type': 'application/json',
    ...options.headers,
  }

  if (token) {
    headers.Authorization = `Bearer ${token}`
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  })

  const data = await response.json().catch(() => ({}))

  if (!response.ok) {
    throw new Error(
      data.detail ||
      data.message ||
      Object.values(data).flat().join(' ') ||
      'Something went wrong'
    )
  }

  return data
}

export const registerUser = (userData) =>
  apiRequest('/auth/register/', {
    method: 'POST',
    body: JSON.stringify(userData),
  })

export const loginUser = (credentials) =>
  apiRequest('/auth/login/', {
    method: 'POST',
    body: JSON.stringify(credentials),
  })

export const getEvents = () =>
  apiRequest('/events/')

export const searchEvents = (filters) => {
  const params = new URLSearchParams(filters)
  return apiRequest(`/events/search/?${params.toString()}`)
}

export const bookTickets = (eventId, tickets) =>
  apiRequest(`/events/${eventId}/book/`, {
    method: 'POST',
    body: JSON.stringify({ tickets }),
  })

export const getMyBookings = () =>
  apiRequest('/bookings/me/')

export const cancelBooking = (bookingId) =>
  apiRequest(`/bookings/${bookingId}/cancel/`, {
    method: 'POST',
  })



export const createEvent = (eventData) =>
  apiRequest('/events/', {
    method: 'POST',
    body: JSON.stringify(eventData),
  })

export const updateEvent = (eventId, eventData) =>
  apiRequest(`/events/${eventId}/`, {
    method: 'PUT',
    body: JSON.stringify(eventData),
  })

export const deleteEvent = (eventId) =>
  apiRequest(`/events/${eventId}/`, {
    method: 'DELETE',
  })

export const addEventSeats = (eventId, seats) =>
  apiRequest(`/events/${eventId}/add-seats/`, {
    method: 'POST',
    body: JSON.stringify({ seats }),
  })

  export const getCurrentUser = () => apiRequest('/auth/me/')

  export const updateEventSeats = (eventId, seats) =>
  apiRequest(`/events/${eventId}/update-seats/`, {
    method: 'POST',
    body: JSON.stringify({ seats }),
  })
  export const reduceEventSeats = (eventId, seats) =>
  apiRequest(`/events/${eventId}/reduce-seats/`, {
    method: 'POST',
    body: JSON.stringify({ seats }),
  })