# Redis From Scratch: A in-memory database made using python

I am building a Redis in-memory database from scratch in Python. The project implements core Redis functionality, including TCP networking, concurrent client connections, RESP parsing, in-memory storage, and key expiration (Check the full feature list below). More features will be added as the project evolves.

![Two clients sharing a key and a session key expiring after three seconds](assets/demo.gif)

## Motivation

Redis is anything but simple. It is an in-memory database with many exciting features, and I've always wanted to build a complete Python project to showcase in my portfolio.

In the era of AI, the art of programming by hand, critical thinking, and software design is gradually losing its charm. Having been coding since 2012, I wanted to get my hands dirty again and step away from AI-driven vibe coding.

This repository will remain free from AI-generated code, with the sole exception of AI-generated assets, some portion of README, and any video used to showcase the project.

## Quickstart

If you have `uv` and `redis-cli` installed and want to quickly test the current list of features:

```sh
git clone https://github.com/ari1337an/redis-from-scratch 
cd redis-from-scratch
uv sync
./run.sh
```

Then from any redis client (e.g. redis-cli) connect to `localhost:6379` and send a ping request: `PING`

### Connect to the Server

Open another terminal and run:

```bash
redis-cli -h localhost -p 6379
```

### Installing Prerequisites

This project has following prerequisites: 

- [uv](https://docs.astral.sh/uv/getting-started/installation/) — Python project and dependency management.
- [redis-cli](https://redis.io/docs/latest/develop/tools/cli/) — Client for interacting with the server.

#### Install `uv` for your operating system:

| Operating System     | Installation                                                                           |
| -------------------- | -------------------------------------------------------------------------------------- |
| macOS                | `brew install uv`                                                                      |
| Linux                | `curl -LsSf https://astral.sh/uv/install.sh \\| sh`                                    |
| Windows (PowerShell) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \\| iex"` |
| Windows (WSL)        | `curl -LsSf https://astral.sh/uv/install.sh \\| sh`                                    |

Verify the installation:

```bash
uv --version
```

Since my project uses shell scripts (`run.sh` and `test.sh`), Windows users should follow the **WSL installation** method.

#### Install `redis-cli` for your operating system:

| Operating System | Installation |
|---|---|
| macOS | `brew install redis` |
| Linux (Ubuntu/Debian) | `sudo apt install redis-tools` |
| Windows (WSL) | `wsl --install`, then run `sudo apt install redis-tools` inside Ubuntu |

## Usage

### Example Commands

```bash
# Verify connectivity
PING
# PONG

# Echo a message
ECHO "Hello, Redis!"
# "Hello, Redis!"

# Store and retrieve a value
SET name Arian
# OK

GET name
# "Arian"

# Set a key with a three-second expiration
SET session active EX 3
# OK

# Retrieve the key after three seconds
GET session
# (nil)
```

### Features

- **TCP and Multithreading** — Supports concurrent client connections using Python's built-in `socket` and `threading` modules, with a dedicated thread for each client. See [`main()`](app/main.py#L64-L78) and [`handle_client()`](app/main.py#L28-L61).

- **RESP Parsing and Encoding** — Implements a custom Redis Serialization Protocol (RESP) parser and encoder, supporting command arrays, simple strings, bulk strings, and null bulk string responses. See [`resp_parser()`](app/resp.py#L60-L111) and [`resp_encode()`](app/resp.py#L115-L119).

- **PING and ECHO** — Implements basic Redis commands for verifying server connectivity and echoing messages using RESP over TCP. See [`app/main.py#L44-L47`](app/main.py#L44-L47).

- **SET and GET** — Implements a shared in-memory key-value store using Python's dictionary data structure, allowing values stored by one client to be accessed by other connected clients. See [`database`](app/main.py#L6), [`handle_set()`](app/main.py#L8-L16), and [`handle_get()`](app/main.py#L18-L23).

- **Key Expiration** — Supports time-to-live (TTL) through the `EX` (seconds) and `PX` (milliseconds) options of the `SET` command. Expiration is checked lazily when a key is accessed. See [expiration assignment](app/main.py#L9-L13), [expiration checking](app/main.py#L18-L23), and [command option handling](app/main.py#L48-L56).

## Contributing

This is a portfolio project for showcasing talents and practicing python without AI. So, contributions won't get merged. But project is MIT licenses, so, if you have any usecase for it then feel free to fork and use it.






