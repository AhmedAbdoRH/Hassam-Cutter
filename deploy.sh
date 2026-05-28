#!/bin/bash

# Video Silence Remover - Quick Deployment Script
# This script helps deploy the application quickly

set -e  # Exit on any error

echo "🚀 Video Silence Remover - Deployment Script"
echo "=============================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Docker is installed
check_docker() {
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
    
    print_success "Docker and Docker Compose are installed"
}

# Check if required files exist
check_files() {
    local required_files=("app.py" "ui.py" "silence_remover.py" "requirements.txt" "Dockerfile" "docker-compose.yml")
    
    for file in "${required_files[@]}"; do
        if [ ! -f "$file" ]; then
            print_error "Required file $file not found!"
            exit 1
        fi
    done
    
    print_success "All required files found"
}

# Build Docker image
build_image() {
    print_status "Building Docker image..."
    docker build -t video-silence-remover .
    print_success "Docker image built successfully"
}

# Start services
start_services() {
    print_status "Starting services..."
    docker-compose up -d
    print_success "Services started successfully"
}

# Wait for services to be ready
wait_for_services() {
    print_status "Waiting for services to be ready..."
    
    # Wait for FastAPI
    local max_attempts=30
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        if curl -s http://localhost:8000/health > /dev/null 2>&1; then
            print_success "FastAPI is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            print_error "FastAPI failed to start after $max_attempts attempts"
            exit 1
        fi
        
        print_status "Waiting for FastAPI... (attempt $attempt/$max_attempts)"
        sleep 2
        ((attempt++))
    done
    
    # Wait for Streamlit
    attempt=1
    while [ $attempt -le $max_attempts ]; do
        if curl -s http://localhost:8501 > /dev/null 2>&1; then
            print_success "Streamlit is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            print_error "Streamlit failed to start after $max_attempts attempts"
            exit 1
        fi
        
        print_status "Waiting for Streamlit... (attempt $attempt/$max_attempts)"
        sleep 2
        ((attempt++))
    done
}

# Show service information
show_info() {
    echo ""
    echo "🎉 Deployment completed successfully!"
    echo "======================================"
    echo ""
    echo "📱 Access your application:"
    echo "   • Streamlit UI: http://localhost:8501"
    echo "   • FastAPI API: http://localhost:8000"
    echo "   • API Docs: http://localhost:8000/docs"
    echo "   • Health Check: http://localhost:8000/health"
    echo ""
    echo "🔧 Management commands:"
    echo "   • View logs: docker-compose logs -f"
    echo "   • Stop services: docker-compose down"
    echo "   • Restart: docker-compose restart"
    echo ""
    echo "📊 Service status:"
    docker-compose ps
}

# Cleanup function
cleanup() {
    print_warning "Cleaning up..."
    docker-compose down
    print_success "Cleanup completed"
}

# Main deployment function
deploy() {
    print_status "Starting deployment process..."
    
    check_docker
    check_files
    build_image
    start_services
    wait_for_services
    show_info
}

# Handle script arguments
case "${1:-deploy}" in
    "deploy")
        deploy
        ;;
    "stop")
        print_status "Stopping services..."
        docker-compose down
        print_success "Services stopped"
        ;;
    "restart")
        print_status "Restarting services..."
        docker-compose restart
        print_success "Services restarted"
        ;;
    "logs")
        print_status "Showing logs..."
        docker-compose logs -f
        ;;
    "status")
        print_status "Service status:"
        docker-compose ps
        ;;
    "clean")
        print_status "Cleaning up..."
        docker-compose down -v
        docker system prune -f
        print_success "Cleanup completed"
        ;;
    "help")
        echo "Usage: $0 [command]"
        echo ""
        echo "Commands:"
        echo "  deploy   - Deploy the application (default)"
        echo "  stop     - Stop all services"
        echo "  restart  - Restart all services"
        echo "  logs     - Show service logs"
        echo "  status   - Show service status"
        echo "  clean    - Clean up containers and images"
        echo "  help     - Show this help message"
        ;;
    *)
        print_error "Unknown command: $1"
        echo "Use '$0 help' for available commands"
        exit 1
        ;;
esac
