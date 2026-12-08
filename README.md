# 100 Days of Code – Python

My progress through the Udemy course **"100 Days of Code: The Complete Python Pro Bootcamp"**. I'm teaching myself programming alongside my work in landscape architecture, and this repository is where I track it.

**Status:** in progress (currently around day 36)

## Projects

| Day | Project | What I practised |
|-----|---------|------------------|
| 16 | [PrettyTable intro](day-16-prettytable-intro) | Using external packages, objects |
| 17 | [Classes intro](day-17-classes-intro) | Writing my own classes, attributes, methods |
| 18 | [Turtle graphics](day-18-turtle-graphics) | Turtle module, random colours, loops |
| 18 | [Hirst painting](day-18-hirst-painting) | Dot painting from a colour palette extracted from an image |
| 20 | [Snake game](day-20-snake-game) | OOP, splitting a program into several classes/files |
| 21 | [Pong game](day-21-pong-game) | OOP, collision detection, keyboard input |
| 24 | [Reading files](day-24-reading-files) | Opening and reading files, file paths |
| 25 | [Squirrel census with pandas](day-25-squirrel-census-pandas) | Reading CSV data, counting and creating DataFrames with pandas |
| 27 | [Mile to km converter](day-27-mile-to-km-converter) | Tkinter GUI, `*args` / `**kwargs` |
| 28 | [Pomodoro timer](day-28-pomodoro-timer) | Tkinter canvas, timers with `after()` |
| 29 | [Password manager](day-29-password-manager) | Password generator, saving and searching JSON, error handling |
| 31 | [Flash card app](day-31-flash-card-app) | French vocabulary trainer with pandas and Tkinter |
| 32 | [Motivational quote email](day-32-motivational-quote-email) | Sending emails with `smtplib`, `datetime` |
| 32 | [Birthday wisher](day-32-birthday-wisher) | Automated birthday emails from a CSV |
| 33 | [Sunrise/sunset API](day-33-sunrise-sunset-api) | First API requests with `requests` |
| 33 | [ISS overhead notifier](day-33-iss-overhead-notifier) | Combining two APIs, email alert |
| 33 | [Kanye quotes app](day-33-kanye-quotes-app) | API + Tkinter GUI |
| 34 | [Quizzler app](day-34-quizzler-app) | True/false quiz with a Tkinter GUI, OOP (questions in Open Trivia DB format) |
| 35 | [Rain alert](day-35-rain-alert) | OpenWeatherMap API, API keys |
| 36 | [Stock news alert](day-36-stock-news-alert) | Stock price and news APIs, email alert |

## Running the projects

Each folder is a separate project. Open it and run `main.py`:

```bash
cd day-20-snake-game
python main.py
```

Some projects use extra packages (for example `pandas`, `requests`). Install them with:

```bash
pip install pandas requests
```

### Projects that need passwords or API keys

The email and API projects (days 32–36) read their passwords and keys from a file called `config.py`. That file is **not** in this repository. To run one of these projects:

1. Copy `config_example.py` in the project folder and rename the copy to `config.py`.
2. Fill in your own email, app password and/or API keys.
