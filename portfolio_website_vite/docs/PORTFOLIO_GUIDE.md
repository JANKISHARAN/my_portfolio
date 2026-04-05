# Portfolio Website - User Guide

## 📧 Where Are Your Contact Messages Saved?

### Database Location
All contact form submissions are automatically saved to **MongoDB** in the `contact_messages` collection.

### How to View Messages

**Option 1: Admin Dashboard (Recommended)**
- Visit: `https://portfolio-craft-203.preview.emergentagent.com/admin/messages`
- This page shows all messages with:
  - Sender's name and email
  - Full message content
  - Timestamp of when it was received
  - Refresh button to load new messages

**Option 2: Direct Database Access**
- Database: MongoDB
- Collection: `contact_messages`
- Location: Check your `/app/backend/.env` file for `DB_NAME`

### Message Structure
Each message contains:
```javascript
{
  "id": "unique-id",
  "name": "Sender Name",
  "email": "sender@email.com",
  "message": "Message content",
  "created_at": "2025-04-04T17:42:00Z",
  "read": false
}
```

## 🎨 Recent Updates Made

### 1. ✅ Removed "Featured" Badge
- Project cards no longer show "Featured" badges
- Cleaner, more uniform project presentation

### 2. ✅ Removed Year from Education
- Education section now shows only degree and institution
- Years have been removed for cleaner look

### 3. ✅ Enhanced Dynamic Design
**New Animations:**
- Floating animated background circles
- Smooth fade-in and slide-in animations
- Hover scale effects on cards and buttons
- Gradient text effects
- Animated skill badges
- Pulse effects on interactive elements

**Improved Visuals:**
- Gradient overlays on hover
- Better color transitions
- Icon animations (rotate on hover)
- Background patterns and decorative elements
- Enhanced shadow effects

### 4. ✅ Updated Resume
- Your latest resume PDF is now active
- Download button serves the updated file

## 📱 Portfolio Sections

1. **Hero** - Professional introduction with animated background
2. **About** - Skills overview with colorful gradient cards
3. **Skills** - Categorized technical skills with icons
4. **Projects** - 3 project showcases (no Featured badges)
5. **Education** - Degrees without years
6. **Certifications** - Professional certifications
7. **Research** - Published research work
8. **Contact** - Working contact form with backend integration
9. **Footer** - Social links and copyright

## 🔗 Important URLs

- **Portfolio Homepage:** https://portfolio-craft-203.preview.emergentagent.com
- **Admin Messages:** https://portfolio-craft-203.preview.emergentagent.com/admin/messages
- **Backend API:** Uses REACT_APP_BACKEND_URL from .env

## 🛠️ Technical Details

**Frontend:**
- React.js with modern hooks
- Shadcn UI components
- Tailwind CSS with custom animations
- Axios for API calls
- React Router for navigation

**Backend:**
- FastAPI
- MongoDB for data storage
- Resume download endpoint
- Contact form API

**Features:**
- ✅ Contact form with MongoDB storage
- ✅ Resume download (actual PDF file)
- ✅ Smooth animations and transitions
- ✅ Responsive design
- ✅ Admin dashboard for messages
- ✅ Social media integration

## 📝 Next Steps

1. Bookmark the admin messages URL to check for new contacts
2. Test the contact form yourself to verify it's working
3. Share your portfolio link with potential employers
4. Update project details in `/app/frontend/src/data/mock.js` as needed

All messages will be automatically saved and can be viewed at any time through the admin dashboard!
