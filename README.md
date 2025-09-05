# Mini-Uber Project

This is a simple FastAPI project demonstrating client-server communication.

## Project Structure
```
mini-uber/
├── server/
│   ├── app/
│   │   ├── __init__.py
│   │   └── main.py
│   └── run.py
└── client/
    └── client.py
```

## Running the Application

1. Start the server:
   ```bash
   cd server
   python run.py
   ```

2. In a separate terminal, run the client:
   ```bash
   cd client
   python client.py
   ```

## Known Issues (Bugs)
1. Server: Has an artificial delay of 5 seconds before responding
2. Client: Uses incorrect Content-Type header
