# 🎬 Top 100 Movies Web Scraper (Python)

This project is a simple **web scraping application** built using Python.  
It scrapes the **Top 100 Movies list** from Empire Online (via the Wayback Machine) and saves the movie rankings into a text file.

---

## 📌 Project Description

The script:
- Fetches a webpage using the `requests` library
- Parses HTML content using `BeautifulSoup`
- Extracts movie titles from the webpage
- Cleans and formats the data
- Saves the final ranked list into a text file (`100movies.txt`)

This project demonstrates **web scraping, data extraction, text processing, and file handling** in Python.

---

## 🛠️ Technologies Used

- Python
- BeautifulSoup (bs4)
- Requests library

---

## 📂 How the Script Works

1. Sends an HTTP request to the webpage containing the movie list  
2. Parses the HTML content using BeautifulSoup  
3. Finds all movie titles using HTML tags and class names  
4. Reverses the list to maintain correct ranking order  
5. Cleans movie titles by removing unwanted characters  
6. Writes the final ranked list to a `.txt` file  

---

## ▶️ How to Run the Project

### 1. Install Required Libraries
```bash
pip install requests beautifulsoup4
````

### 2. Run the Script

```bash
python main.py
```

### 3. Output

A file named **`100movies.txt`** will be created containing the Top 100 movies in ranked order.

---

## 📄 Sample Output

```
1) The Shawshank Redemption
2) The Godfather
3) The Dark Knight
...
100) The Silence of the Lambs
```

---

## 🚀 What I Learned

* How to scrape data from websites using Python
* How to parse and navigate HTML documents
* How to clean and structure extracted data
* How to save structured data to a file

---

## ⚠️ Note

This project uses a **Wayback Machine URL** to avoid scraping a live website and is intended for **learning purposes only**.

---

## 👤 Author

**Mohd Salam**
Computer Engineering Graduate
Aspiring AI Engineer

---