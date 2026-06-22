import streamlit as st

from scraper import scrape_blog
from llm_agent import generate_post
from reviewer import review_post
from linkedin_poster import post_to_linkedin

st.set_page_config(page_title="AI LinkedIn Agent", layout="centered")

st.title("🚀 Blog → LinkedIn Auto Posting AI Agent")

url = st.text_input("Enter Blog URL")

if st.button("Generate & Post"):

    if url:

        st.info("🔍 Scraping blog...")
        data = scrape_blog(url)

        st.info("🧠 Generating post using AI...")
        post = generate_post(data)

        st.subheader("🔥 Generated Post")
        st.write(post)

        st.info("🧪 Reviewing post quality...")
        review = review_post(post)

        st.json(review)

        if review["approved"]:

            st.info("📤 Posting to LinkedIn...")

            result = post_to_linkedin(post)

            st.success("Posted Successfully 🚀")
            st.json(result)

        else:
            st.error("Post not approved by reviewer agent")

    else:
        st.error("Please enter a valid URL")