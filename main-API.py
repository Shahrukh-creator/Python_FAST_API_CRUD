# FLASK --- Micro web framework for python and also use to create API's
# FLASK --- It is also a server which will be running our API's

# pip3 --- It's the python package manager used to intall the packages and libraries in python

from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/get-user/<user_id>', methods=['GET'])

def getUser(user_id):
    # user_id = request.args.get('user_id')
    # print(user_id)
    user_data = {
        "user_id": user_id,
        "name": "John Doe",
        "email": "user@gmail.com"
    }

    extra = request.args.get('extra')
    if extra == 'true':
        user_data['extra'] = "This is extra data"
    
    return jsonify(user_data), 200


@app.route('/create-user', methods=['POST'])

def createUser():
    user_data = request.get_json()
    print(user_data)
    return jsonify(user_data,{"message": "User created successfully"}), 201
    

if __name__ == '__main__':
    app.run(debug=True)