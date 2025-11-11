#!/usr/bin/env node

/**
 * Setup Script for Automated Paper Revaluation System
 * This script helps set up the development environment
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

console.log('🚀 Setting up Automated Paper Revaluation System...\n');

// Check if Node.js version is compatible
const nodeVersion = process.version;
const majorVersion = parseInt(nodeVersion.split('.')[0].substring(1));

if (majorVersion < 16) {
  console.error('❌ Node.js version 16 or higher is required. Current version:', nodeVersion);
  process.exit(1);
}

console.log('✅ Node.js version check passed:', nodeVersion);

// Create necessary directories
const directories = [
  'backend/uploads',
  'backend/logs',
  'frontend/dist'
];

directories.forEach(dir => {
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
    console.log(`📁 Created directory: ${dir}`);
  }
});

// Copy environment files
const envFiles = [
  {
    source: 'backend/config.env',
    target: 'backend/.env'
  }
];

envFiles.forEach(({ source, target }) => {
  if (fs.existsSync(source) && !fs.existsSync(target)) {
    fs.copyFileSync(source, target);
    console.log(`📄 Created ${target} from ${source}`);
  }
});

console.log('\n🎉 Setup completed successfully!');
console.log('\n📋 Next steps:');
console.log('1. Install dependencies: npm run install-all');
console.log('2. Start MongoDB (if using local instance)');
console.log('3. Start the application: npm run dev');
console.log('\n🔗 Access the application at:');
console.log('   Frontend: http://localhost:3000');
console.log('   Backend:  http://localhost:5000');
console.log('\n👤 Demo credentials:');
console.log('   Email:    teacher@demo.com');
console.log('   Password: demo123');
