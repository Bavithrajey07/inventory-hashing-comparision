# 📦 Online Inventory Management System

### 🔐 Collision Resolution Using Hashing Techniques

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white](https://img.shields.io/badge/Flask-000000?style=for-the-badge\&logo=flask\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge\&logo=html5\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge\&logo=css3\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge\&logo=javascript\&logoColor=black)" />
\</p>

---

## 🌟 About The Project

The **Online Inventory Management System** is a web-based application that demonstrates how hashing techniques manage product information and handle collisions.

This project implements and compares two important collision resolution techniques:

- 🔗 **Separate Chaining**
- 📍 **Open Addressing (Linear Probing)**

It provides an interactive visualizer where users can insert products, observe collisions and understand how each technique stores data.

## 🎯 Project Objectives

- Understand the concept of hashing and hash tables.
- Implement Separate Chaining.
- Implement Open Addressing using Linear Probing.
- Visualize collision resolution in real time.
- Compare the performance of both techniques.

## ⚙️ Technologies Used

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| 🐍 Python    | Backend implementation    |
| 🌶️ Flask    | Web application framework |
| 🌐 HTML      | Webpage structure         |
| 🎨 CSS       | User interface styling    |
| ⚡ JavaScript | Interactive visualization |

## 🧠 Collision Resolution Techniques

### 1️⃣ Separate Chaining

Separate Chaining handles collisions by maintaining a list of elements at each hash table index.

When multiple products generate the same hash index, they are stored in the same bucket.

### 2️⃣ Open Addressing – Linear Probing

Linear Probing handles collisions by searching for the next available empty position in the hash table.

If a collision occurs, the algorithm checks the next index until an empty slot is found.

## 🔢 Hash Function

The live visualizer uses the following hash function:

`h(key) = sum(ASCII values of characters in key) % 7`

- Hash table capacity: **7**
- Index range: **0–6**
- Collision handling: Separate Chaining and Linear Probing

## ✨ Key Features

- 📥 Insert product details
- 🔗 Visualize Separate Chaining
- 📍 Visualize Linear Probing
- 💥 Observe collision handling
- 🔄 Reset the hash tables
- 📊 Compare execution times using benchmarking
- ⏱️ Understand time complexity

## 📂 Project Structure

```text
inventory-hashing-comparison/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── public/
    ├── script.js
    └── style.css
```

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- pip (Python package manager)
- Git

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/Bavithrajey07/inventory-hashing-comparison.git
```

**2. Navigate to the project directory**

```bash
cd inventory-hashing-comparison
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python app.py
```

**5. Open in your browser**

```text
http://127.0.0.1:5000
```

## 📊 Performance Comparison

| Operation  | Separate Chaining | Linear Probing |
| ---------- | ----------------- | -------------- |
| Insertion  | Average O(1)      | Average O(1)   |
| Searching  | Average O(1)      | Average O(1)   |
| Worst Case | O(n)              | O(n)           |

*Actual performance depends on the hash function, load factor and collision distribution.*

## 🌍 Real-World Applications

- 🛒 Inventory management systems
- 🏷️ Product identification and lookup
- 🗄️ Database indexing
- 🔍 Fast data retrieval systems

## 🔮 Future Enhancements

- Database integration for permanent product storage.
- Product deletion and update operations.
- Dynamic hash table resizing.
- Implementation of additional collision resolution techniques.
- Enhanced performance analysis and visualization.

## 🎓 Conclusion

This project demonstrates how hashing and collision resolution techniques can be applied to inventory management. Through interactive visualization and performance benchmarking, users can understand the working principles, advantages and limitations of Separate Chaining and Linear Probing.

---

\<p align="center">   💻 \<b>Built as an MCA Data Structures and Algorithms Project\</b>   \<br/>   ⭐ Exploring Data Structures Through Practical Implementation ⭐ \</p>
