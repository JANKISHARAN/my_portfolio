# Backend Integration Contracts

## Overview
This document outlines the backend implementation for the portfolio website, including API endpoints, data models, and frontend integration strategy.

## Current Mock Data
**Location:** `/app/frontend/src/data/mock.js`

**Mocked Features:**
1. Contact form submission (shows success toast, doesn't save)
2. Resume download (shows toast, no actual file download)
3. All portfolio data (personal info, projects, education, etc.) - stored in frontend

## Backend Implementation Plan

### 1. Contact Form API

**Endpoint:** `POST /api/contact`

**Request Body:**
```json
{
  "name": "string",
  "email": "string",
  "message": "string"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Message sent successfully",
  "id": "contact_id"
}
```

**MongoDB Model:**
```python
{
  "_id": "ObjectId",
  "name": "string",
  "email": "string",
  "message": "string",
  "created_at": "datetime",
  "read": "boolean"
}
```

### 2. Resume Management API

**Upload Endpoint:** `POST /api/resume/upload`
- Accepts PDF file
- Stores in `/app/backend/static/resume.pdf`
- Returns success message

**Download Endpoint:** `GET /api/resume/download`
- Returns resume PDF file
- Content-Type: application/pdf
- Content-Disposition: attachment

**Check Endpoint:** `GET /api/resume/status`
- Returns whether resume exists and last updated time

### 3. Portfolio Data API (Optional - Keep in Frontend)

Since portfolio data is static and doesn't need frequent updates, we'll keep it in the frontend mock.js file. This reduces API calls and improves performance.

## Frontend Integration Changes

### Contact.jsx
**Change:** Update form submission handler
```javascript
// Current: Mock toast notification
// New: API call to POST /api/contact
const response = await axios.post(`${API}/contact`, formData);
toast({ title: "Message Sent!", description: response.data.message });
```

### Contact.jsx - Resume Download
**Change:** Update download handler
```javascript
// Current: Mock toast notification  
// New: Download actual file
window.location.href = `${API}/resume/download`;
```

## File Structure

**Backend Files to Create/Modify:**
- `/app/backend/server.py` - Add new routes
- `/app/backend/models.py` - Define Contact model (new file)
- `/app/backend/static/` - Directory for resume storage

**Frontend Files to Modify:**
- `/app/frontend/src/components/Contact.jsx` - Integrate API calls

## Error Handling

**Backend:**
- Validate email format
- Validate required fields
- Handle file upload errors
- Return appropriate HTTP status codes

**Frontend:**
- Show error toasts for failed submissions
- Validate form before submission
- Handle network errors gracefully

## Testing Checklist

1. ✅ Contact form submission saves to MongoDB
2. ✅ Resume upload works correctly
3. ✅ Resume download returns correct file
4. ✅ Form validation works (both frontend and backend)
5. ✅ Error messages display correctly
6. ✅ Toast notifications show success/error states
