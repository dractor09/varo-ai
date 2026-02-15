#!/usr/bin/env python3
"""
Varo AI Deployment Utility
Membantu setup dan deploy aplikasi ke Vercel + Railway
"""

import os
import sys
import subprocess
import json
from pathlib import Path

class VaroDeployment:
    def __init__(self):
        self.root_dir = Path(__file__).parent
        self.backend_dir = self.root_dir / 'backend'
        self.frontend_dir = self.root_dir / 'frontend'
    
    def print_header(self, title):
        """Print colored section header"""
        print(f"\n{'='*50}")
        print(f"  {title}")
        print(f"{'='*50}\n")
    
    def run_command(self, cmd, cwd=None):
        """Run shell command and return result"""
        try:
            result = subprocess.run(
                cmd, 
                shell=True, 
                cwd=cwd, 
                capture_output=True, 
                text=True
            )
            if result.returncode != 0:
                print(f"❌ Error: {result.stderr}")
                return False
            print(f"✅ {result.stdout}")
            return True
        except Exception as e:
            print(f"❌ Exception: {str(e)}")
            return False
    
    def check_prerequisites(self):
        """Check if all prerequisites are installed"""
        self.print_header("🔍 Checking Prerequisites")
        
        checks = {
            'git': 'git --version',
            'node': 'node --version',
            'npm': 'npm --version',
            'python': 'python --version'
        }
        
        missing = []
        for tool, cmd in checks.items():
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ {tool}: {result.stdout.strip()}")
            else:
                print(f"❌ {tool}: NOT FOUND")
                missing.append(tool)
        
        if missing:
            print(f"\n⚠️  Missing tools: {', '.join(missing)}")
            print("Please install the missing tools and try again.")
            return False
        
        return True
    
    def init_git(self):
        """Initialize Git repository"""
        self.print_header("📝 Initializing Git Repository")
        
        if (self.root_dir / '.git').exists():
            print("✅ Git already initialized")
            return True
        
        commands = [
            f'git init',
            f'git add .',
            f'git commit -m "Initial commit - Varo AI Project"'
        ]
        
        for cmd in commands:
            print(f"Running: {cmd}")
            if not self.run_command(cmd, self.root_dir):
                return False
        
        return True
    
    def setup_backend(self):
        """Setup backend Python environment"""
        self.print_header("🐍 Setting up Backend")
        
        # Create venv
        if not (self.backend_dir / 'venv').exists():
            print("Creating virtual environment...")
            if not self.run_command('python -m venv venv', self.backend_dir):
                return False
        
        # Install dependencies
        print("Installing dependencies...")
        activate = self.backend_dir / 'venv' / 'Scripts' / 'activate.bat'
        if activate.exists():
            cmd = f'{activate} && pip install -r requirements.txt'
        else:
            cmd = f'. venv/bin/activate && pip install -r requirements.txt'
        
        return self.run_command(cmd, self.backend_dir)
    
    def setup_frontend(self):
        """Setup frontend Node.js environment"""
        self.print_header("📱 Setting up Frontend")
        
        print("Installing npm packages...")
        return self.run_command('npm install', self.frontend_dir)
    
    def test_local(self):
        """Test application locally"""
        self.print_header("🧪 Testing Application Locally")
        
        print("Testing backend...")
        backend_result = self.run_command('python -c "from app import app; print(\\'Backend OK\\')"', self.backend_dir)
        
        print("\nTesting frontend...")
        frontend_result = self.run_command('npm list express >/dev/null && echo "Frontend OK"', self.frontend_dir)
        
        return backend_result and frontend_result
    
    def show_vercel_steps(self):
        """Show Vercel deployment steps"""
        self.print_header("📱 Vercel Frontend Deployment")
        
        steps = """
1. Go to https://vercel.com/new
2. Login with GitHub
3. Select repository: varo-ai
4. Framework: Node.js
5. Root Directory: frontend
6. Environment Variables:
   - API_URL: https://varo-ai-backend.railway.app
7. Click Deploy

✅ Your frontend will be available at: https://varo-ai.vercel.app
"""
        print(steps)
    
    def show_railway_steps(self):
        """Show Railway deployment steps"""
        self.print_header("🐍 Railway Backend Deployment")
        
        steps = """
1. Go to https://railway.app/new
2. Login with GitHub
3. Select repository: varo-ai
4. Root Directory: backend
5. Service Type: Python
6. Wait for build...
7. Go to Settings → Variables
   - FLASK_ENV: production
   - DEBUG: False
8. Deploy

✅ Your backend will be available at: https://[PROJECT].railway.app
"""
        print(steps)
    
    def run(self):
        """Main deployment flow"""
        print("🚀 Varo AI Deployment Utility\n")
        
        # Check prerequisites
        if not self.check_prerequisites():
            sys.exit(1)
        
        # Initialize Git
        if os.getenv('SKIP_GIT') != 'true':
            if not self.init_git():
                print("⚠️  Git initialization failed (but continuing...)")
        
        # Setup environments
        # if not self.setup_backend():
        #     print("❌ Backend setup failed")
        #     sys.exit(1)
        
        # if not self.setup_frontend():
        #     print("❌ Frontend setup failed")
        #     sys.exit(1)
        
        # Test local
        # if not self.test_local():
        #     print("❌ Local tests failed")
        #     sys.exit(1)
        
        # Show deployment steps
        self.show_vercel_steps()
        self.show_railway_steps()
        
        self.print_header("✅ Deployment Ready!")
        print("""
Next steps:
1. Push code to GitHub (if not done):
   git remote add origin https://github.com/YOUR_USERNAME/varo-ai.git
   git push -u origin main

2. Deploy to Vercel (see steps above)
3. Deploy to Railway (see steps above)
4. Test at: https://varo-ai.vercel.app

For detailed instructions, see DEPLOY_CHECKLIST.md
""")

if __name__ == '__main__':
    deployer = VaroDeployment()
    deployer.run()
