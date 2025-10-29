from flask import Flask, request, render_template
from controllers.image_generator_controller import ImageGeneratorController
import os

app = Flask(__name__)
app.secret_key = os.getenv('api_key')

image_generator_controller = ImageGeneratorController()

@app.route('/api/get_images', methods=['GET'])
def get_images():
    return image_generator_controller.get_images()

@app.route('/api/generate_image', methods=['POST'])
def generate_image():
    user_input = request.json.get('user_input')
    return image_generator_controller.generate_image(user_input)

@app.route('/') 
def index():
    return render_template('image_generator.html')


if __name__ == '__main__':
    app.run(port=3000, host='0.0.0.0', debug=True)
