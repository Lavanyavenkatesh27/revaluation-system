# Automated Paper Revaluation System using OCR

A comprehensive web application that automates paper evaluation using OCR technology with fair and transparent results.

## 🎯 Features

- **OCR Processing**: Extract text from uploaded answer sheets using Tesseract.js
- **Automated Evaluation**: Compare extracted text with answer keys using string similarity
- **Dashboard Analytics**: View evaluation statistics with interactive charts
- **PDF Report Generation**: Generate detailed evaluation reports
- **Modern UI**: Glassmorphism design with animations and dark/light mode
- **Responsive Design**: Works on all screen sizes

## 🛠️ Tech Stack

- **Frontend**: React.js, Tailwind CSS, Framer Motion, Chart.js
- **Backend**: Node.js, Express.js, Tesseract.js, jsPDF
- **Database**: MongoDB with Mongoose
- **Authentication**: JWT

## 🚀 Quick Start

### Prerequisites
- Node.js 16+ 
- MongoDB (local or Atlas)
- Git

### Installation

1. **Clone and setup**:
```bash
git clone <repository-url>
cd automated-revaluation-system
node setup.js
```

2. **Install dependencies**:
```bash
npm run install-all
```

3. **Configure environment**:
```bash
# Backend (.env)
MONGO_URI=mongodb://localhost:27017/revaluation_system
JWT_SECRET=your_super_secret_jwt_key_here_2024
PORT=5000
NODE_ENV=development
FRONTEND_URL=http://localhost:3000
```

4. **Start MongoDB** (if using local instance):
```bash
# Windows
net start MongoDB

# macOS/Linux
sudo systemctl start mongod
```

5. **Start the application**:
```bash
npm run dev
```

### Access URLs
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000
- **API Health Check**: http://localhost:5000/api/health

## 🔐 Demo Login

- **Email**: teacher@demo.com
- **Password**: demo123

*Note: Click "Initialize Demo Teacher" on the login page if the demo account doesn't exist.*

## 📁 Project Structure

```
automated-revaluation-system/
├── backend/
│   ├── server.js              # Main server file
│   ├── config/
│   │   └── db.js              # Database connection
│   ├── controllers/
│   │   ├── authController.js  # Authentication logic
│   │   ├── uploadController.js # File upload handling
│   │   └── evaluateController.js # Evaluation logic
│   ├── models/
│   │   ├── Teacher.js         # Teacher schema
│   │   ├── Evaluation.js     # Evaluation schema
│   │   └── Paper.js          # Paper schema
│   ├── routes/
│   │   ├── authRoutes.js      # Auth endpoints
│   │   ├── uploadRoutes.js    # Upload endpoints
│   │   └── evaluateRoutes.js  # Evaluation endpoints
│   ├── utils/
│   │   ├── ocrProcessor.js    # OCR processing
│   │   ├── evaluationEngine.js # Evaluation algorithms
│   │   └── pdfGenerator.js    # PDF generation
│   └── middleware/
│       └── auth.js            # JWT middleware
├── frontend/
│   ├── src/
│   │   ├── components/        # Reusable components
│   │   ├── pages/            # Main pages
│   │   ├── contexts/         # React contexts
│   │   └── App.jsx           # Main app component
│   └── public/               # Static assets
└── package.json              # Root package.json
```

## 📊 Features Overview

### 🧾 Upload & OCR
- Drag-and-drop file upload (PDF/Image)
- Real-time OCR processing with Tesseract.js
- Progress tracking and loading indicators
- Extracted text preview

### 🧠 Evaluation System
- String similarity algorithms for text comparison
- Automated scoring with fairness metrics
- Pass/Fail determination
- Confidence scoring

### 📊 Dashboard Analytics
- Interactive charts (Chart.js)
- Statistics cards with animations
- Performance trends
- Marks distribution

### 📄 Report Generation
- PDF reports with jsPDF
- Detailed evaluation summaries
- Download functionality
- Professional formatting

### 🎨 UI/UX Features
- Glassmorphism design
- Framer Motion animations
- Dark/Light mode toggle
- Responsive design
- Toast notifications

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/login` - Teacher login
- `POST /api/auth/register` - Teacher registration
- `GET /api/auth/profile` - Get profile
- `PUT /api/auth/profile` - Update profile

### Upload & Processing
- `POST /api/upload` - Upload file and process OCR
- `GET /api/upload/status/:paperId` - Get processing status
- `GET /api/upload/papers` - Get all papers

### Evaluation
- `POST /api/evaluate` - Evaluate paper
- `GET /api/evaluate` - Get all evaluations
- `GET /api/evaluate/:id` - Get specific evaluation
- `GET /api/evaluate/:id/report` - Download PDF report
- `GET /api/evaluate/dashboard/stats` - Get dashboard statistics

## 🧪 Testing

The application includes mock data for testing when the backend is not available. All features can be tested with the demo teacher account.

## 🚀 Deployment

### Frontend (Netlify/Vercel)
1. Build the frontend: `cd frontend && npm run build`
2. Deploy the `dist` folder to your hosting service
3. Set environment variables in your hosting platform

### Backend (Render/Heroku)
1. Deploy the backend folder
2. Set environment variables:
   - `MONGO_URI` (MongoDB Atlas connection string)
   - `JWT_SECRET`
   - `PORT`
   - `FRONTEND_URL`

### Database (MongoDB Atlas)
1. Create a MongoDB Atlas cluster
2. Get the connection string
3. Update `MONGO_URI` in your backend environment

## 🐛 Troubleshooting

### Common Issues

1. **MongoDB Connection Error**
   - Ensure MongoDB is running locally or Atlas connection string is correct
   - Check firewall settings

2. **OCR Processing Fails**
   - Ensure uploaded files are valid images or PDFs
   - Check file size limits (10MB max)

3. **Frontend Build Errors**
   - Clear node_modules and reinstall: `rm -rf node_modules && npm install`
   - Check Node.js version compatibility

4. **Port Already in Use**
   - Change PORT in backend/.env
   - Kill existing processes on the port

### Development Tips

- Use browser dev tools to monitor API calls
- Check backend logs for detailed error messages
- Use the health check endpoint to verify backend status
- Test with different file types and sizes

## 📝 License

MIT License - feel free to use this project for educational purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Create an issue in the repository

---

**Built with ❤️ for automated paper evaluation**
