# 🎨 COMPLETE PORTFOLIO WEBSITE CODE & STRUCTURE

## 📋 Table of Contents
1. [Project Structure](#project-structure)
2. [Backend Code](#backend-code)
3. [Frontend Code](#frontend-code)
4. [Configuration Files](#configuration-files)
5. [How to Run](#how-to-run)

---

## 📁 PROJECT STRUCTURE

```
portfolio-website/
├── backend/
│   ├── server.py                 # FastAPI server with all API routes
│   ├── models.py                 # Pydantic models for validation
│   ├── utils.py                  # Utility functions
│   ├── requirements.txt          # Python dependencies
│   ├── .env                      # Environment variables
│   └── static/
│       └── resume.pdf            # Your resume file
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.jsx           # Navigation header
│   │   │   ├── Hero.jsx             # Hero section with animations
│   │   │   ├── About.jsx            # About section
│   │   │   ├── Skills.jsx           # Skills with categories
│   │   │   ├── Projects.jsx         # Project showcase
│   │   │   ├── Education.jsx        # Education & achievements
│   │   │   ├── Contact.jsx          # Contact form (backend integrated)
│   │   │   ├── Footer.jsx           # Footer
│   │   │   ├── AdminMessages.jsx    # Admin dashboard for messages
│   │   │   └── ui/                  # Shadcn UI components (40+ files)
│   │   │       ├── button.jsx
│   │   │       ├── card.jsx
│   │   │       ├── input.jsx
│   │   │       ├── badge.jsx
│   │   │       ├── textarea.jsx
│   │   │       └── ...
│   │   ├── data/
│   │   │   └── mock.js              # Portfolio data
│   │   ├── hooks/
│   │   │   └── use-toast.js         # Toast notifications
│   │   ├── lib/
│   │   │   └── utils.js             # Utility functions
│   │   ├── App.js                   # Main app with routing
│   │   ├── App.css                  # Custom animations
│   │   ├── index.js                 # React entry point
│   │   └── index.css                # Global styles + Tailwind
│   ├── public/
│   │   └── index.html
│   ├── package.json                 # Dependencies
│   ├── tailwind.config.js           # Tailwind config
│   └── .env                         # Frontend env variables
│
├── contracts.md                     # API documentation
└── PORTFOLIO_GUIDE.md              # User guide
```

---

## 🔧 BACKEND CODE

### 📄 backend/server.py
**Purpose:** Main FastAPI server with all API endpoints

**Key Features:**
- Contact form submission (POST /api/contact)
- Get all messages (GET /api/contact/messages)
- Resume download (GET /api/resume/download)
- Resume status (GET /api/resume/status)
- Resume upload (POST /api/resume/upload)

**File Location:** `/app/backend/server.py`

**Dependencies:**
- FastAPI
- Motor (MongoDB async driver)
- Pydantic for data validation
- Python-dotenv for environment variables

---

### 📄 backend/models.py
**Purpose:** Pydantic models for data validation

**Models:**
1. `ContactMessage` - Full contact message with metadata
2. `ContactMessageCreate` - For creating new messages (validation)
3. `ContactMessageResponse` - API response model

**File Location:** `/app/backend/models.py`

---

### 📄 backend/utils.py
**Purpose:** Utility functions for file management

**Functions:**
- `get_resume_path()` - Returns resume file path
- `resume_exists()` - Checks if resume file exists
- `get_resume_last_modified()` - Gets last modified timestamp

**File Location:** `/app/backend/utils.py`

---

### 📄 backend/requirements.txt
```txt
fastapi==0.110.1
uvicorn==0.25.0
boto3>=1.34.129
requests-oauthlib>=2.0.0
cryptography>=42.0.8
python-dotenv>=1.0.1
pymongo==4.5.0
pydantic>=2.6.4
email-validator>=2.2.0
pyjwt>=2.10.1
passlib>=1.7.4
tzdata>=2024.2
motor==3.3.1
pytest>=8.0.0
black>=24.1.1
isort>=5.13.2
flake8>=7.0.0
mypy>=1.8.0
python-jose>=3.3.0
requests>=2.31.0
pandas>=2.2.0
numpy>=1.26.0
python-multipart>=0.0.9
jq>=1.6.0
typer>=0.9.0
```

---

### 📄 backend/.env
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=portfolio_db
CORS_ORIGINS=*
```

---

## 💻 FRONTEND CODE

### 📄 frontend/src/data/mock.js
**Purpose:** All portfolio data in one place (easy to update)

**Contains:**
- Personal information (name, email, phone, photo, social links)
- About summary
- Skills (categorized)
- Projects (3 projects with details)
- Education
- Certifications
- Research papers

**File Location:** `/app/frontend/src/data/mock.js`

**To Update Your Info:** Edit this file!

---

### 📄 frontend/src/App.js
**Purpose:** Main application with routing

**Routes:**
- `/` - Homepage (all portfolio sections)
- `/admin/messages` - Admin dashboard to view contact messages

**File Location:** `/app/frontend/src/App.js`

---

### 📄 frontend/src/index.js
**Purpose:** React entry point

**Setup:**
- Wraps App with BrowserRouter for routing
- Renders to root element

**File Location:** `/app/frontend/src/index.js`

---

### 📄 frontend/src/components/Header.jsx
**Purpose:** Navigation header with smooth scroll

**Features:**
- Fixed header that changes on scroll
- Smooth scroll to sections
- Mobile hamburger menu
- "Get in Touch" CTA button

---

### 📄 frontend/src/components/Hero.jsx
**Purpose:** Hero section with dynamic animations

**Features:**
- Animated floating background circles
- Profile photo with glow effect
- Gradient text for name
- CTA buttons (View Work, Contact)
- Social media links (GitHub, LinkedIn, Email)
- Sparkle icon with availability badge

**Animations:**
- Slide-in effects
- Float animations
- Pulse effects
- Scale on hover

---

### 📄 frontend/src/components/About.jsx  
**Purpose:** About section with highlights

**Features:**
- Personal summary
- 4 highlight cards with gradient icons
- Hover effects with colored backgrounds
- Icons: Code, Palette, BarChart, Lightbulb

**Animations:**
- Fade-in
- Scale and rotate on hover
- Card lift effect

---

### 📄 frontend/src/components/Skills.jsx
**Purpose:** Skills categorized by type

**Categories:**
1. Programming Languages
2. Web Development
3. Machine Learning
4. Data Analysis

**Features:**
- Category icons (Code, Palette, Brain, Database)
- Skill badges with gradient colors
- Hover effects
- Staggered animations

---

### 📄 frontend/src/components/Projects.jsx
**Purpose:** Project showcase cards

**Features:**
- 3 project cards
- NO "Featured" badges (removed)
- Project title, description, duration
- Technology badges
- GitHub code button
- Gradient overlays on hover
- Decorative background elements
- Code icon in header

**Animations:**
- Fade-in-up with stagger
- Scale and lift on hover
- Button icon rotation

---

### 📄 frontend/src/components/Education.jsx
**Purpose:** Education, Certifications, and Research

**Features:**
- Education cards (NO years shown - removed)
- Certifications with year
- Research papers
- Icon headers for each section

---

### 📄 frontend/src/components/Contact.jsx
**Purpose:** Contact form with backend integration

**Features:**
- Contact form (name, email, message)
- Backend API integration
- Loading states
- Toast notifications (success/error)
- Download resume button with status check
- Contact information display
- Social media links

**API Calls:**
- POST /api/contact - Submit message
- GET /api/resume/status - Check if resume exists
- GET /api/resume/download - Download resume

---

### 📄 frontend/src/components/AdminMessages.jsx
**Purpose:** Admin dashboard to view contact messages

**Features:**
- Fetch all messages from backend
- Display message cards with sender info
- Refresh button
- Database information panel
- Loading states
- Empty state
- Formatted timestamps

**API Call:**
- GET /api/contact/messages

**Access:** Visit `/admin/messages` route

---

### 📄 frontend/src/components/Footer.jsx
**Purpose:** Footer with social links

**Features:**
- Copyright with heart icon
- Social media links (GitHub, LinkedIn, Email)
- Tech stack info
- Hover effects

---

### 📄 frontend/src/App.css
**Purpose:** Custom animations and styles

**Animations Defined:**
- `fadeIn` - Fade in with up movement
- `fadeInUp` - Fade in from bottom
- `slideInLeft` - Slide in from left
- `slideInRight` - Slide in from right
- `pulse-slow` - Slow pulse effect
- `float` - Floating animation

**Utility Classes:**
- `.gradient-text` - Gradient text effect
- `.glass-effect` - Glass morphism
- `.card-hover-effect` - Card shine on hover

---

### 📄 frontend/src/index.css
**Purpose:** Global styles and Tailwind CSS

**Contains:**
- Tailwind directives (@tailwind base, components, utilities)
- CSS variables for theme colors
- Dark mode support
- Global font settings

---

### 📄 frontend/package.json
**Key Dependencies:**
- react ^19.0.0
- react-router-dom ^7.5.1
- axios ^1.8.4
- @radix-ui/* (Shadcn UI components)
- lucide-react ^0.507.0 (Icons)
- tailwindcss ^3.4.17

---

### 📄 frontend/tailwind.config.js
**Purpose:** Tailwind CSS configuration

**Customizations:**
- Custom color palette
- CSS variables integration
- Dark mode class strategy
- Custom animations
- Border radius variables

---

### 📄 frontend/.env
```env
REACT_APP_BACKEND_URL=https://portfolio-craft-203.preview.emergentagent.com
WDS_SOCKET_PORT=443
ENABLE_HEALTH_CHECK=false
```

---

## 🚀 HOW TO RUN

### Backend Setup
```bash
cd /app/backend

# Install dependencies
pip install -r requirements.txt

# Make sure MongoDB is running
# Update .env with your MongoDB URL

# Run server
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
```

### Frontend Setup
```bash
cd /app/frontend

# Install dependencies
yarn install

# Update .env with your backend URL

# Run development server
yarn start
```

### Access
- **Portfolio:** http://localhost:3000
- **Admin Dashboard:** http://localhost:3000/admin/messages
- **Backend API:** http://localhost:8001/api

---

## 📊 API ENDPOINTS

### Contact Form
**POST** `/api/contact`
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "message": "Hello!"
}
```

### Get All Messages
**GET** `/api/contact/messages`

### Resume Status
**GET** `/api/resume/status`

### Download Resume
**GET** `/api/resume/download`

### Upload Resume
**POST** `/api/resume/upload`
- Form data with PDF file

---

## 📝 HOW TO CUSTOMIZE

### Update Your Information
Edit `/app/frontend/src/data/mock.js`:
- Change name, email, phone
- Update project details
- Add/remove skills
- Update education

### Change Colors
Edit `/app/frontend/src/index.css`:
- Modify CSS variables
- Change gradient colors in components

### Add New Sections
1. Create new component in `/app/frontend/src/components/`
2. Import in `App.js`
3. Add to HomePage component

### Modify Animations
Edit `/app/frontend/src/App.css`:
- Add new @keyframes animations
- Adjust animation durations

---

## 🗄️ DATABASE STRUCTURE

### Collection: contact_messages
```javascript
{
  "_id": ObjectId,
  "id": "uuid",
  "name": "string",
  "email": "string",
  "message": "string",
  "created_at": "ISO datetime string",
  "read": false
}
```

---

## 🎯 KEY FEATURES

✅ **Fully Responsive** - Mobile, tablet, desktop
✅ **Smooth Animations** - Float, fade, slide effects
✅ **Contact Form** - With MongoDB storage
✅ **Resume Download** - Actual PDF file
✅ **Admin Dashboard** - View all messages
✅ **Dynamic Design** - Gradient overlays, hover effects
✅ **Professional Layout** - Modern, clean design
✅ **Fast Performance** - Optimized React code
✅ **SEO Ready** - Semantic HTML structure
✅ **Accessible** - ARIA labels, keyboard navigation

---

## 📦 FILES YOU CAN DOWNLOAD

All code is located in:
- `/app/backend/` - Backend code
- `/app/frontend/src/` - Frontend code

You can zip and download the entire project!

---

## 🔗 IMPORTANT LINKS

- **Live Portfolio:** https://portfolio-craft-203.preview.emergentagent.com
- **Admin Messages:** https://portfolio-craft-203.preview.emergentagent.com/admin/messages
- **GitHub:** https://github.com/JANKISHARAN
- **LinkedIn:** https://www.linkedin.com/in/janki-sharan-468052310

---

## 💡 TIPS

1. **To update resume:** Replace `/app/backend/static/resume.pdf`
2. **To check messages:** Visit `/admin/messages` route
3. **To change content:** Edit `/app/frontend/src/data/mock.js`
4. **To add animations:** Use CSS classes from `App.css`
5. **To change colors:** Edit Tailwind config or CSS variables

---

## 🆘 SUPPORT

If you need to modify anything:
1. Backend changes: Edit files in `/app/backend/`
2. Frontend changes: Edit files in `/app/frontend/src/`
3. Content changes: Edit `/app/frontend/src/data/mock.js`
4. Style changes: Edit `App.css` or `index.css`

**All your contact messages are automatically saved in MongoDB!**

---

Made with ❤️ by Janki Sharan
