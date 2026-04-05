# 🎨 Janki Sharan - Portfolio Website (Vite Edition)

A modern, blazing-fast portfolio website built with **Vite + React + FastAPI**.

## ⚡ What's New - Vite Edition

This version uses **Vite** instead of Create React App for:
- 🚀 **10x faster** development server startup
- ⚡ **Lightning-fast** Hot Module Replacement (HMR)
- 📦 **Optimized** production builds
- 🔥 **Better** developer experience

## 📋 Quick Start

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
```

### Frontend Setup (Vite)

```bash
cd frontend
npm install
# or
yarn install

# Start Vite dev server
npm run dev
# or
yarn dev
```

Frontend runs on: http://localhost:3000

## 🆕 Vite-Specific Changes

1. **Environment Variables**: Use `VITE_` prefix instead of `REACT_APP_`
   - `VITE_BACKEND_URL` in `.env`
   - Access via `import.meta.env.VITE_BACKEND_URL`

2. **File Extensions**: JSX files use `.jsx` extension
   - `App.jsx`, `index.jsx` (not `.js`)

3. **Config File**: `vite.config.js` instead of `craco.config.js`

4. **Index HTML**: Located in `frontend/` root (not `public/`)

5. **Scripts**:
   - `npm run dev` - Start dev server
   - `npm run build` - Production build
   - `npm run preview` - Preview production build

## 📱 Features

✅ Ultra-fast development with Vite
✅ Responsive design
✅ Contact form with MongoDB
✅ Resume download
✅ Admin dashboard (/admin/messages)
✅ Smooth animations
✅ Modern UI with Shadcn

## 📊 Tech Stack

**Frontend:**
- ⚡ Vite 8.0.3
- React 19
- Tailwind CSS
- Shadcn UI

**Backend:**
- FastAPI
- MongoDB
- Motor (async driver)

## 🔧 Configuration

### Frontend .env
```
VITE_BACKEND_URL=http://localhost:8001
```

### Backend .env
```
MONGO_URL=mongodb://localhost:27017
DB_NAME=portfolio_db
```

## 📝 Customization

Edit `frontend/src/data/mock.js` to update:
- Personal info
- Projects
- Skills
- Education

## 🚀 Deployment

```bash
cd frontend
npm run build
# Build output: frontend/build/
```

## 📚 Documentation

See `docs/` folder for detailed documentation.

---

Made with ❤️ by Janki Sharan | Powered by Vite ⚡
