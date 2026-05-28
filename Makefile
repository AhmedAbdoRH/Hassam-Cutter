# Video Silence Remover - Makefile
# تسهيل تشغيل وإدارة المشروع

.PHONY: help build run stop clean logs test dev prod

# Default target
help:
	@echo "Video Silence Remover - Available Commands:"
	@echo ""
	@echo "Development:"
	@echo "  dev          - تشغيل في وضع التطوير (محلي)"
	@echo "  build        - بناء صورة Docker"
	@echo "  run          - تشغيل باستخدام Docker Compose"
	@echo "  stop         - إيقاف الخدمات"
	@echo "  logs         - عرض السجلات"
	@echo "  clean        - تنظيف الحاويات والصور"
	@echo ""
	@echo "Production:"
	@echo "  prod         - تشغيل في وضع الإنتاج"
	@echo "  prod-build   - بناء صورة الإنتاج"
	@echo "  prod-stop    - إيقاف الإنتاج"
	@echo ""
	@echo "Testing:"
	@echo "  test         - تشغيل الاختبارات"
	@echo "  test-api     - اختبار API"
	@echo "  test-ui      - اختبار UI"
	@echo ""
	@echo "Maintenance:"
	@echo "  install      - تثبيت المتطلبات محلياً"
	@echo "  update       - تحديث المتطلبات"
	@echo "  backup       - نسخ احتياطي للملفات"

# Development commands
dev:
	@echo "🚀 Starting development environment..."
	@echo "FastAPI: http://localhost:8000"
	@echo "Streamlit: http://localhost:8501"
	@echo ""
	@echo "Press Ctrl+C to stop"
	@uvicorn app:app --host 0.0.0.0 --port 8000 --reload &
	@streamlit run ui.py --server.port 8501 --server.address 0.0.0.0

build:
	@echo "🔨 Building Docker image..."
	docker build -t video-silence-remover .

run:
	@echo "🐳 Starting with Docker Compose..."
	docker-compose up -d
	@echo "✅ Services started!"
	@echo "FastAPI: http://localhost:8000"
	@echo "Streamlit: http://localhost:8501"

stop:
	@echo "🛑 Stopping services..."
	docker-compose down

logs:
	@echo "📋 Showing logs..."
	docker-compose logs -f

clean:
	@echo "🧹 Cleaning up..."
	docker-compose down -v
	docker system prune -f
	docker image prune -f

# Production commands
prod:
	@echo "🚀 Starting production environment..."
	docker-compose -f docker-compose.prod.yml up -d
	@echo "✅ Production services started!"

prod-build:
	@echo "🔨 Building production image..."
	docker build -t video-silence-remover:prod .

prod-stop:
	@echo "🛑 Stopping production services..."
	docker-compose -f docker-compose.prod.yml down

# Testing commands
test:
	@echo "🧪 Running tests..."
	python test_final_app.py
	python test_auto_download.py

test-api:
	@echo "🧪 Testing API..."
	python test_final_app.py

test-ui:
	@echo "🧪 Testing UI..."
	@echo "Please test manually at http://localhost:8501"

# Maintenance commands
install:
	@echo "📦 Installing requirements..."
	pip install -r requirements.txt

update:
	@echo "🔄 Updating requirements..."
	pip install --upgrade -r requirements.txt

backup:
	@echo "💾 Creating backup..."
	@mkdir -p backups
	tar -czf backups/backup-$(shell date +%Y%m%d-%H%M%S).tar.gz temp/ logs/ --exclude="*.tmp" --exclude="*.log"

# Health check
health:
	@echo "🏥 Checking service health..."
	@curl -s http://localhost:8000/health | python -m json.tool || echo "❌ API not responding"
	@curl -s http://localhost:8501 > /dev/null && echo "✅ Streamlit is running" || echo "❌ Streamlit not responding"

# Quick start
quick-start: build run
	@echo "🎉 Quick start completed!"
	@echo "Visit http://localhost:8501 to use the application"

# Full setup
setup: install build run
	@echo "🎉 Full setup completed!"
	@echo "Visit http://localhost:8501 to use the application"
