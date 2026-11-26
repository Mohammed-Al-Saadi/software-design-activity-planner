from string import Template

PALETTE = {
    "bg": "#F2F6EF",
    "surface": "#FFFFFF",
    "text": "#203B2D",
    "title": "#174A35",
    "heading": "#245C3B",
    "border": "#DCE7D8",
    "input_bg": "#F9FCF7",
    "input_border": "#C9D9C5",
    "input_hover": "#80A889",
    "input_focus": "#548563",
    "selection": "#DCEFE0",
    "primary": "#355B45",
    "primary_hover": "#477557",
    "primary_pressed": "#274433",
    "disabled": "#8FA897",
    "disabled_text": "#E8F0E9",
    "scroll_track": "#E7EEE4",
    "scroll_handle": "#B5C9B2",
    "error_bg": "#FDECEC",
    "error_text": "#A32626",
    "error_border": "#E8A4A4",
    "error_accent": "#C83C3C",
}

_QSS = Template("""
    QGroupBox {
                   background-color: #FFFFFF;
                   color: #245C3B;
                   border: 1px solid #DCE7D8;
                   border-radius: 16px;
                   margin-top: 20px;
                   padding: 16px;
                   font-size: 21px;
                   font-weight: bold;
               }
               QGroupBox::title {
                   subcontrol-origin: margin;
                   subcontrol-position: top left;
                   left: 18px;
                   padding: 2px 10px;
                   color: #245C3B;
                   background-color: #F2F6EF;
               }
   
               QLabel {
                   color: #355B45;
                   font-size: 18px;
                   font-weight: 600;
                   background: transparent;
               }
   
               QLineEdit {
                   background-color: #F7FAF6;
                   color: #203B2D;
                   border: 1px solid #C9D9C5;
                   border-radius: 12px;
                   padding: 10px 14px;
                   min-height: 24px;
                   font-size: 13px;
               }
   
               QLineEdit:focus {
                   border: 2px solid #548563;
                   background-color: #FFFFFF;
               }
   
               QLineEdit::placeholder {
                   color: #91A395;
               }
   
               /* CHECKBOX */
               QCheckBox {
                   color: #355B45;
                   background: transparent;
                   spacing: 10px;
                   padding: 6px;
                   font-size: 13px;
                   font-weight: 500;
               }
               QCheckBox::indicator {
                   width: 20px;
                   height: 20px;
                   border: 2px solid #80A889;
                   border-radius: 6px;
                   background-color: #FFFFFF;
               }
   
               QCheckBox::indicator:hover {
                   border: 2px solid #548563;
                   background-color: #EDF5ED;
               }
   
               QCheckBox::indicator:checked {
                   background-color: #355B45;
                   border: 2px solid #355B45;
                   image: url(assets/check.svg);
               }
   
               /* SORT DROPDOWN */
               QComboBox {
                   background-color: #F7FAF6;
                   color: #203B2D;
                   border: 1px solid #C9D9C5;
                   border-radius: 10px;
                   padding: 9px 12px;
                   min-height: 22px;
                   font-size: 13px;
               }
   
               QComboBox:hover {
                   border: 1px solid #548563;
               }
   
               QComboBox:focus {
                   border: 2px solid #548563;
               }
   
               QComboBox::drop-down {
                   border: none;
                   width: 30px;
               }
   
               QComboBox QAbstractItemView {
                   background-color: #FFFFFF;
                   color: #203B2D;
                   selection-background-color: #DCEFE0;
                   selection-color: #203B2D;
                   border: 1px solid #C9D9C5;
                   padding: 5px;
               }
   
               /* FACILITY LIST */
               QListWidget {
                   background-color: #F7FAF6;
                   color: #203B2D;
                   border: 1px solid #D5E3D2;
                   border-radius: 10px;
                   padding: 6px;
                   font-size: 13px;
                   outline: none;
               }
   
               QListWidget::item {
                   padding: 9px 8px;
                   border-radius: 6px;
                   margin: 2px;
               }
   
               QListWidget::item:hover {
                   background-color: #EDF5ED;
               }
   
               QListWidget::item:selected {
                   background-color: #DCEFE0;
                   color: #203B2D;
               }""")

STYLESHEET = _QSS.substitute(PALETTE)