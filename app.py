import streamlit as st
import random
import time

# --- הגדרות הדף ---
st.set_page_config(page_title="מדד המענה", page_icon="📞")

st.title("📞 מדד המענה הרשמי")
st.write("הכנס שם של אדם, מוצר, או טכנולוגיה, והמערכת האלגוריתמית שלנו תקבע באופן חד משמעי: **האם זה נותן מענה?**")

st.divider()

# --- קבלת קלט מהמשתמש ---
name_to_check = st.text_input("מי או מה עומד למבחן המענה?", placeholder="לדוגמה: עומר, React, פיצה...")

# --- כפתור הבדיקה ---
if st.button("בדוק עכשיו 🔍", type="primary", use_container_width=True):
    
    # מוודאים שהמשתמש באמת הכניס שם ולא לחץ סתם
    if not name_to_check.strip():
        st.warning("חבוב, אי אפשר לבדוק אוויר. תכניס שם קודם!")
    else:
        # אנימציית טעינה מותחת
        with st.spinner(f"מחשב את רמת המענה של {name_to_check}..."):
            time.sleep(1.5) # קצת מתח לא הזיק לאף אחד
            
            # ההגרלה: נותן או לא נותן? (50-50)
            gives_maane = random.choice([True, False])
            
            # --- הצגת התוצאה ---
            if gives_maane:
                st.success(f"✅ איזה יופי! **{name_to_check}** נותן מענה מושלם! אפשר ללכת הביתה מוקדם.")
                st.balloons() # חגיגה אמיתית
            else:
                st.error(f"❌ פדיחה... **{name_to_check}** ממש לא נותן מענה. צריך לחשב מסלול מחדש.")
                
st.divider()
st.caption("התוצאות מבוססות על אלגוריתם אקראי לחלוטין ואין לייחס להן שום משמעות בעולם האמיתי.")
