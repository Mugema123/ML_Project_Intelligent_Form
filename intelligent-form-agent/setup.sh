#!/bin/bash

# Setup script for Intelligent Form Agent

echo "🚀 Setting up Intelligent Form Agent"
echo "===================================="

# Check if we're in the right directory
if [ ! -f "main.py" ]; then
    echo "❌ Please run this script from the intelligent-form-agent directory"
    exit 1
fi

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "❌ Ollama is not installed. Please install it from https://ollama.com/"
    exit 1
fi

echo "✅ Ollama found"

# Check if Tesseract is installed
if ! command -v tesseract &> /dev/null; then
    echo "⚠️  Tesseract OCR not found. Installing..."
    
    # Detect OS and install Tesseract
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        sudo apt-get update && sudo apt-get install -y tesseract-ocr
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        brew install tesseract
    else
        echo "❌ Please install Tesseract OCR manually for your OS"
        exit 1
    fi
fi

echo "✅ Tesseract OCR found"

# Pull required Ollama models
echo "📥 Pulling required Ollama models..."
ollama pull llama3
ollama pull nomic-embed-text

echo "✅ Models downloaded"

# Create virtual environment
echo "🐍 Setting up Python environment..."
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install --upgrade pip
pip install -r requirements.txt

echo "✅ Python dependencies installed"

# Create data directory
mkdir -p data

echo "📁 Created data directory for your documents"

# Make scripts executable
chmod +x main.py
chmod +x examples.py

echo ""
echo "🎉 Setup complete!"
echo ""
echo "To use the agent:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Place your documents in the 'data/' directory"
echo "3. Run examples: python examples.py"
echo "4. Or use directly: python main.py 'Your question' data/your_file.pdf"
echo ""
echo "Supported formats: PDF, DOCX, PNG, JPG, TXT, HTML, and more!"
