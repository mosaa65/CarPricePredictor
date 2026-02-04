# 🚗 Smart Car Valuator | مقيّم السيارات الذكي

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

## 📋 Overview | نظرة عامة

**Smart Car Valuator** is an intelligent car price prediction system that helps buyers and sellers determine the fair market value of used cars. The system analyzes historical data and predicts car prices based on brand, year, mileage, and overall condition.

**مقيّم السيارات الذكي** هو نظام ذكي لتوقع أسعار السيارات يساعد المشترين والبائعين على تحديد القيمة السوقية العادلة للسيارات المستعملة. يقوم النظام بتحليل البيانات التاريخية وتوقع أسعار السيارات بناءً على الماركة، سنة الصنع، الممشى، والحالة العامة.

---

## ✨ Features | المميزات

- 🎯 **Accurate Price Prediction** - توقع دقيق للأسعار
- 🖥️ **User-Friendly GUI** - واجهة مستخدم سهلة الاستخدام
- 📊 **Data-Driven Analysis** - تحليل مبني على البيانات
- 🚀 **Fast & Lightweight** - سريع وخفيف
- 🌐 **Bilingual Support** - دعم ثنائي اللغة (عربي/إنجليزي)
- 📈 **Rule-Based Model** - نموذج مبني على القواعد الإحصائية

---

## 🛠️ Technologies Used | التقنيات المستخدمة

- **Python 3.8+**
- **Tkinter** - للواجهة الرسومية
- **Pandas** - لمعالجة البيانات
- **CSV** - لتخزين البيانات
- **JSON** - لحفظ إعدادات النموذج

---

## 📦 Installation | التثبيت

### Prerequisites | المتطلبات

Make sure you have Python 3.8 or higher installed on your system.

تأكد من تثبيت Python 3.8 أو أحدث على جهازك.

### Steps | الخطوات

1. **Clone the repository | استنساخ المستودع**
   ```bash
   git clone https://github.com/yourusername/CarPricePredictor.git
   cd CarPricePredictor
   ```

2. **No external dependencies required!**  
   البرنامج لا يحتاج أي مكتبات خارجية إضافية!

---

## 🚀 Usage | الاستخدام

### Step 1: Generate Training Data (Optional)
البيانات موجودة مسبقاً، لكن إذا أردت إعادة توليدها:

```bash
python generate_car_data.py
```

### Step 2: Train the Model
تدريب النموذج لاستخراج قواعد التسعير:

```bash
python train_model_simple.py
```

This will create a `model_config.json` file with pricing rules.

### Step 3: Run the Application
تشغيل الواجهة الرسومية:

```bash
python app_gui.py
```

### Alternative: Streamlit Web Interface
للواجهة التفاعلية على المتصفح (يتطلب تثبيت streamlit):

```bash
pip install streamlit
streamlit run app.py
```

---

## 📊 How It Works | كيف يعمل النظام

```mermaid
flowchart LR
    A[User Input<br/>إدخال المستخدم] --> B[GUI Interface<br/>واجهة المستخدم]
    B --> C[Model Config<br/>ملف القواعد]
    C --> D[Price Calculation<br/>حساب السعر]
    D --> E[Result Display<br/>عرض النتيجة]
```

### Pricing Algorithm | خوارزمية التسعير

The system calculates the car price using the following formula:

```
Final Price = (Base Price - Age Depreciation - Mileage Depreciation) × Condition Multiplier
```

Where:
- **Base Price** = Average price for the brand
- **Age Depreciation** = Depreciation per year × Age
- **Mileage Depreciation** = Depreciation per km × Total mileage
- **Condition Multiplier** = Excellent (1.1), Good (1.0), Fair (0.8)

---

## 📂 Project Structure | بنية المشروع

```
CarPricePredictor/
│
├── app_gui.py              # Main GUI application (Tkinter)
├── app.py                  # Streamlit web interface
├── train_model_simple.py   # Model training script
├── generate_car_data.py    # Data generation script
├── car_prices.csv          # Training dataset (2000 cars)
├── model_config.json       # Saved model configuration
├── architecture_diagram.svg # System architecture diagram
└── README.md               # This file
```

---

## 📸 Screenshots | لقطات الشاشة

### Desktop Application
![Desktop App Interface](architecture_diagram.svg)

---

## 🎯 Supported Brands | الماركات المدعومة

- ✅ Toyota | تويوتا
- ✅ Honda | هوندا
- ✅ Ford | فورد
- ✅ BMW | بي إم دبليو

---

## 🧪 Dataset Information | معلومات البيانات

- **Total Records**: 2,000 cars
- **Features**: Brand, Year (2010-2026), Mileage, Condition
- **Price Range**: 1,000 - 170,000 SAR
- **Data Format**: CSV

---

## 🤝 Contributing | المساهمة

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

المساهمات مرحب بها! يمكنك:
- الإبلاغ عن الأخطاء
- اقتراح ميزات جديدة
- إرسال طلبات السحب

---

## 📝 License | الترخيص

This project is licensed under the MIT License - see the LICENSE file for details.

هذا المشروع مرخص بموجب ترخيص MIT.

---

## 👨‍💻 Author | المطور

**Your Name**  
📧 Email: your.email@example.com  
🔗 GitHub: [@yourusername](https://github.com/yourusername)

---

## 🙏 Acknowledgments | شكر وتقدير

- Built with ❤️ using Python
- Arabic UI support for better accessibility
- Simple and effective rule-based prediction model

تم البناء بـ ❤️ باستخدام Python  
دعم اللغة العربية لسهولة الوصول  
نموذج توقع بسيط وفعال مبني على القواعد

---

## 📞 Support | الدعم

If you encounter any issues or have questions, please open an issue on GitHub.

إذا واجهت أي مشاكل أو لديك أسئلة، يرجى فتح تذكرة على GitHub.

---

<div align="center">
  
**⭐ Don't forget to star this repo if you found it helpful! ⭐**

**⭐ لا تنسَ تقييم المشروع بنجمة إذا وجدته مفيداً! ⭐**

</div>
