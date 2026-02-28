import sys
sys.path.insert(0, r'd:\AMD\adaptive-edu-ai\backend')
sys.path.insert(0, r'd:\AMD\adaptive-edu-ai')
from backend.main import generate_video_from_text
print('Function imported successfully')
video_path = generate_video_from_text('Test video from mcp_pylance')
print('Video path:', video_path)
