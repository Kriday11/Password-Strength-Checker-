{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ed9ec31d-8496-4cb9-b42d-3051f0d6f44e",
   "metadata": {},
   "outputs": [],
   "source": [
    "\n",
    "from password_checker import check_password_strength, get_strength_rating\n",
    "\n",
    "import streamlit as st\n",
    "\n",
    "st.set_page_config(\n",
    "    page_title=\"Password Strength Checker\",\n",
    "    page_icon=\"🔒\",\n",
    "    layout=\"centered\"\n",
    ")\n",
    "\n",
    "st.title(\"🔒 Password Strength Checker\")\n",
    "st.write(\"Check how secure your password is!\")\n",
    "\n",
    "\n",
    "password = st.text_input(\"Enter your password:\", type=\"password\")\n",
    "\n",
    "if password:\n",
    "    score, feedback = check_password_strength(password)\n",
    "    rating = get_strength_rating(score)\n",
    "    \n",
    "\n",
    "    col1, col2 = st.columns(2)\n",
    "    with col1:\n",
    "        st.metric(\"Score\", f\"{score}/10\")\n",
    "    with col2:\n",
    "        st.metric(\"Strength\", rating)\n",
    "    \n",
    "    st.progress(score/10)\n",
    "    \n",
    "    st.subheader(\"Detailed Analysis:\")\n",
    "    for item in feedback:\n",
    "        if \"✅\" in item:\n",
    "            st.success(item)\n",
    "        elif \"❌\" in item:\n",
    "            st.error(item)\n",
    "        else:\n",
    "            st.warning(item)\n",
    "    \n",
    "    if score < 6:\n",
    "        st.info(\"\"\"\n",
    "        💡 **Tips for stronger password:**\n",
    "        - Use at least 12 characters\n",
    "        - Mix uppercase and lowercase\n",
    "        - Add numbers and special characters\n",
    "        - Avoid common words\n",
    "        \"\"\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.0"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
