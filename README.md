# Direct Messaging Platform with GUI Integration

A Python-based direct messaging application that allows users to send, receive, and manage messages through a graphical user interface (GUI). The application uses the Direct Messaging Server Protocol (DSP) to communicate with a remote server and supports message retrieval and local data storage.

## Features

- **Graphical User Interface:** Built with Tkinter to provide an interactive and user-friendly messaging experience.
- **Direct Messaging:** Send private messages to other users through a messaging server.
- **Message Retrieval:** Retrieve messages from the server to view incoming conversations.
- **Server Communication:** Uses Python sockets and the DSP protocol to exchange data between the client and server.
- **Local Data Storage:** Stores user profile information and messages locally for future access.
- **JSON Data Handling:** Uses JSON to structure and process communication between the application and the server.

## Technologies Used

- **Language:** Python
- **GUI Framework:** Tkinter
- **Networking:** Python Socket Programming
- **Data Format:** JSON
- **Communication Protocol:** Direct Messaging Server Protocol (DSP)
- **Data Storage:** Local file-based storage

## How It Works

1. **Connect to Server:** The application establishes a connection with a messaging server using Python sockets.
2. **User Authentication:** Users provide their credentials to communicate with the server.
3. **Send Messages:** Users compose messages through the GUI, which are formatted using DSP and transmitted to the server.
4. **Retrieve Messages:** The application requests messages from the server and displays them in the interface.
5. **Store Data:** Messages and user information can be saved locally for future access.

## Getting Started

### Prerequisites

- Python 3
- Tkinter (typically included with Python)
- Access to a compatible DSP messaging server

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/yeqiw1/Direct-Messaging-Platform-with-GUI-Integration.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Direct-Messaging-Platform-with-GUI-Integration/a5
   ```

3. Run the application's GUI entry-point Python file.

4. Enter the required server and account information to begin using the messaging platform.

## Project Highlights

This project demonstrates the integration of network programming, data management, and graphical user interface development in Python. It focuses on building a functional client-server messaging system while providing an accessible interface for users.

Key concepts include:

- Client-server architecture
- Socket-based network communication
- Protocol-based message exchange
- GUI development and event handling
- JSON parsing and data persistence

## Author

**Katy Wu**

Software Engineering | University of California, Irvine

[GitHub](https://github.com/yeqiw1)
