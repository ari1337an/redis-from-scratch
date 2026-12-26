# Redis From Scratch: An in-memory database in python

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

# Add jobs at both ends
RPUSH jobs mail
# (integer) 1
LPUSH jobs sync
# (integer) 2

# Inspect the queue
LLEN jobs
# (integer) 2
LRANGE jobs 0 -1
# 1) "sync"
# 2) "mail"

# Pop both jobs, then wait one second for another
LPOP jobs 2
# 1) "sync"
# 2) "mail"
BLPOP jobs 1
# (nil)
```

### Features

- **TCP and Multithreading** — The server listens on `localhost:6379` and starts a dedicated thread for each client. See [`main()`](app/main.py#L6) and [`handle_client()`](app/handle_client.py#L6).

- **RESP Parsing and Encoding** — Parses Redis Serialization Protocol (RESP) command arrays containing simple and bulk strings. Encodes replies as strings, integers, arrays, and null values. See [`resp_parser()`](app/resp.py#L60), [`resp_encode()`](app/resp.py#L115), [`resp_encode_arr()`](app/resp.py#L121), and [response helpers](app/literals.py#L1-L11).

- **Command Pipelining** — Processes multiple commands from a single TCP read in order and keeps incomplete commands in the client buffer until more data arrives. See the [client buffer loop](app/handle_client.py#L21-L38) and [`execute_command()`](app/execute.py#L16).

- **PING and ECHO** — `PING` returns `PONG` to verify connectivity. `ECHO` returns the message supplied by the client. See [`command_handle_ping()`](app/commands/ping.py#L1) and [`command_handle_echo()`](app/commands/echo.py#L4).

- **SET and GET** — Stores key-value pairs in a shared Python dictionary so one client can retrieve values written by another. See [`keyvaluestore`](app/data/inmemorydatabase.py#L11), [`handle_set()`](app/commands/set.py#L19), and [`handle_get()`](app/commands/get.py#L15).

- **Key Expiration** — `SET` accepts a time to live in seconds (`EX`) or milliseconds (`PX`). `GET` checks the expiration time and removes expired keys on access. See [expiration options](app/commands/set.py#L9-L17), [deadline calculation](app/commands/set.py#L19-L28), and [expiration checks](app/commands/get.py#L20-L23).

- **LPUSH and RPUSH** — Adds one or more elements to the left or right end of a list and returns the resulting length. See [`listdb`](app/data/inmemorydatabase.py#L12), [`command_handle_lpush()`](app/commands/lpush.py#L9), and [`command_handle_rpush()`](app/commands/rpush.py#L9).

- **LLEN and LRANGE** — `LLEN` returns the number of elements in a list. `LRANGE` reads a range of elements, with `0 -1` selecting the entire list. See [`command_handle_llen()`](app/commands/llen.py#L8) and [`command_handle_lrange()`](app/commands/lrange.py#L10).

- **LPOP** — Removes and returns the leftmost element. With an explicit count, it returns an array of up to that many elements. See [`command_handle_lpop()`](app/commands/lpop.py#L9).

- **BLPOP** — Returns the list key and the leftmost element. If the list is empty, the client waits for a push or a timeout in seconds. A timeout of `0` waits indefinitely. See [`command_handle_blpop()`](app/commands/blpop.py#L11) and [`null_array_resp()`](app/literals.py#L4).

- **FIFO Ordering for Blocked Clients** — A shared lock protects list operations and a queue tracks waiting clients for each key. Pushes assign elements to the longest-waiting clients first and wake each one through its own `threading.Event`. See [`WaitingClient`](app/data/inmemorydatabase.py#L5-L8), [waiting queues and lock](app/data/inmemorydatabase.py#L13-L14), and the wake-up logic in [`LPUSH`](app/commands/lpush.py#L19-L22) and [`RPUSH`](app/commands/rpush.py#L18-L21).

## Contributing

This is a portfolio project for showcasing talents and practicing python without AI. So, contributions won't get merged. But project is MIT licenses, so, if you have any usecase for it then feel free to fork and use it.






