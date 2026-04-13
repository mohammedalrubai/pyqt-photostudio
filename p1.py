import sys
import cv2
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QComboBox, QFileDialog, QVBoxLayout, QMessageBox, QHBoxLayout
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import numpy as np


class ImageFilterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("تطبيق فلتر الصور")
        self.setGeometry(100, 100, 500, 400)
        self.setWindowIcon(QIcon("f.jpg"))

        self.layout = QVBoxLayout(self)
        self.layout.setSpacing(15)
        self.layout.setContentsMargins(20, 20, 20, 20)

        self.browse_button = QPushButton("استعراض")
        self.browse_button.setFixedSize(100, 50)
        self.browse_button.setStyleSheet("""
            background-color: #2196F3;
            border: 2px solid #1976D2; 
            border-radius: 10px; 
            font-size: 16px; 
            font-weight: bold;
        """)
        self.browse_button.setStyleSheet(self.browse_button.styleSheet() + """
            QPushButton:hover {
                background-color: #1976D2;
                color: white; 
            }
        """)
        self.browse_button.clicked.connect(self.browse_image)

        self.capture_button = QPushButton("التقاط صورة")
        self.capture_button.setFixedSize(100, 50)
        self.capture_button.setStyleSheet("""
            background-color: #FF9800;
            border: 2px solid #F57C00; 
            border-radius: 10px; 
            font-size: 16px; 
            font-weight: bold;
        """)
        self.capture_button.setStyleSheet(self.capture_button.styleSheet() + """
            QPushButton:hover {
                background-color: #F57C00;
                color: white; 
            }
        """)
        self.capture_button.clicked.connect(self.capture_image)

        h_browse_layout = QHBoxLayout()
        h_browse_layout.addWidget(self.browse_button)
        h_browse_layout.addWidget(self.capture_button)

        self.layout.addLayout(h_browse_layout)

        self.label_filter = QLabel("اختر فلتر:")
        self.label_filter.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.layout.addWidget(self.label_filter)

        self.filter_combo = QComboBox()
        self.filter_combo.addItems([
            "اختر فلتر", 
            "Blur (تعتيم)", 
            "Contour (خطوط محيطية)", 
            "Detail (تفاصيل)", 
            "Emboss (بروز)", 
            "Find Edges (البحث عن الحواف)", 
            "Smooth (تنعيم)", 
            "Rotate 90 Degrees (تدوير 90 درجة)", 
            "Darken (تعتيم)", 
            "Lighten (إضاءة)", 
            "Contrast (تباين)", 
            "Grayscale (تدرج الرمادي)", 
            "Invert Colors (عكس الألوان)", 
            "فلتر العصر الفكتوري (تأثير فني قديم)"
        ])
        self.layout.addWidget(self.filter_combo)

        self.label_name = QLabel("أدخل اسم الصورة الجديدة:")
        self.label_name.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.layout.addWidget(self.label_name)

        self.new_name = QLineEdit()
        self.new_name.setPlaceholderText("مثال: new_image")
        self.layout.addWidget(self.new_name)

        self.save_button = QPushButton("حفظ")
        self.save_button.setFixedSize(100, 50)
        self.save_button.setStyleSheet("""
            background-color: #4CAF50;
            border: 2px solid #388E3C; 
            border-radius: 10px; 
            font-size: 18px; 
            font-weight: bold;
        """)
        self.save_button.setStyleSheet(self.save_button.styleSheet() + """
            QPushButton:hover {
                background-color: #388E3C;  
                color: white; 
            }
        """)
        self.save_button.clicked.connect(self.show_image)

        self.cancel_button = QPushButton("إلغاء")
        self.cancel_button.setFixedSize(100, 50)
        self.cancel_button.setStyleSheet("""
            background-color: #f44336;
            border: 2px solid #D32F2F; 
            border-radius: 10px; 
            font-size: 18px; 
            font-weight: bold;
        """)
        self.cancel_button.setStyleSheet(self.cancel_button.styleSheet() + """
            QPushButton:hover {
                background-color: #D32F2F;  
                color: white; 
            }
        """)
        self.cancel_button.clicked.connect(self.cancel_action)

        h_layout = QHBoxLayout()
        h_layout.addWidget(self.cancel_button, alignment=Qt.AlignmentFlag.AlignLeft)
        h_layout.addWidget(self.save_button, alignment=Qt.AlignmentFlag.AlignRight)

        self.layout.addLayout(h_layout)
        self.setLayout(self.layout)

    def browse_image(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "اختر صورة", "", "Image Files (*.jpg *.jpeg *.png)")
        if file_name:
            self.image_path = file_name

    def capture_image(self):
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            QMessageBox.warning(self, "خطأ", "لا يمكن فتح الكاميرا.")
            return

        ret, frame = cap.read()
        if ret:
            self.image_path = "captured_image.png"
            cv2.imwrite(self.image_path, frame)
            QMessageBox.information(self, "نجاح", "تم التقاط الصورة بنجاح!")
        else:
            QMessageBox.warning(self, "خطأ", "فشل في التقاط الصورة.")

        cap.release()

    def apply_filter(self, image_path, filter_type):
        img = Image.open(image_path)

        filters = {
            "Blur (تعتيم)": img.filter(ImageFilter.BLUR),
            "Contour (خطوط محيطية)": img.filter(ImageFilter.CONTOUR),
            "Detail (تفاصيل)": img.filter(ImageFilter.DETAIL),
            "Emboss (بروز)": img.filter(ImageFilter.EMBOSS),
            "Find Edges (البحث عن الحواف)": img.filter(ImageFilter.FIND_EDGES),
            "Smooth (تنعيم)": img.filter(ImageFilter.SMOOTH),
            "Rotate 90 Degrees (تدوير 90 درجة)": img.rotate(90),
            "Darken (تعتيم)": ImageEnhance.Brightness(img).enhance(0.5),
            "Lighten (إضاءة)": ImageEnhance.Brightness(img).enhance(1.5),
            "Contrast (تباين)": ImageEnhance.Contrast(img).enhance(1.5),
            "Grayscale (تدرج الرمادي)": img.convert("L"),
            "Invert Colors (عكس الألوان)": ImageOps.invert(img.convert("RGB")),
            "فلتر العصر الفكتوري (تأثير فني قديم)": self.victorian_filter(img)
        }

        return filters.get(filter_type, None)

    def victorian_filter(self, img):
        img = img.convert("RGB")
        img = ImageEnhance.Contrast(img).enhance(1.5)
        img = ImageOps.colorize(img.convert("L"), "#704214", "#C0C0C0")
        return img

    def show_image(self):
        new_image_name = self.new_name.text()

        if not hasattr(self, 'image_path'):
            QMessageBox.warning(self, "خطأ", "يرجى اختيار صورة.")
            return

        if not new_image_name:
            QMessageBox.warning(self, "خطأ", "يرجى إدخال اسم الصورة الجديدة.")
            return

        if not self.filter_combo.currentText() or self.filter_combo.currentText() == "اختر فلتر":
            QMessageBox.warning(self, "خطأ", "يرجى اختيار فلتر.")
            return

        filter_type = self.filter_combo.currentText()
        filtered_image = self.apply_filter(self.image_path, filter_type)

        if filtered_image:
            self.save_image(filtered_image, new_image_name)
        else:
            QMessageBox.warning(self, "خطأ", "فشل في تطبيق الفلتر.")

    def save_image(self, image, new_image_name):
        save_path, _ = QFileDialog.getSaveFileName(self, "حفظ الصورة", new_image_name, "Image Files (*.jpg *.jpeg *.png)")
        if save_path:
            try:
                image.save(save_path)
                QMessageBox.information(self, "نجاح", "تم حفظ الصورة بنجاح!")
            except Exception as e:
                QMessageBox.warning(self, "خطأ", f"فشل في حفظ الصورة: {e}")

    def cancel_action(self):
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ImageFilterApp()
    window.show()
    sys.exit(app.exec())