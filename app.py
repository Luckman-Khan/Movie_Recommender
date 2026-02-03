import streamlit as st
import pickle
import pandas as pd
<<<<<<< HEAD
<<<<<<< HEAD

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[movie_index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []

    for i in distances[1:6]:
        recommended_movie_names.append(movies.iloc[i[0]].title)
    return recommended_movie_names

# Ensure these filenames match your local files (moveis.pkl vs movies_dict.pkl)
movies_dict = pickle.load(open('moveis.pkl', 'rb')) 
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))
=======
=======
>>>>>>> f15f4eb0a0f0f4806084f7a6547a16ab74d7dd94
import requests



def recommend(movie):
  movie_index = movies[movies['title'] == movie].index[0]
  distances = sorted(list(enumerate(similarity[movie_index])), reverse=True,key= lambda x:x[1])
  recommended_movie_names = []


  for i in distances[1:6]:
      movie_id = movies.iloc[i[0]].movie_id
      recommended_movie_names.append(movies.iloc[i[0]].title)
  return recommended_movie_names

movies_dict = pickle.load(open('movies_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl','rb'))

print(movies_dict)
<<<<<<< HEAD
>>>>>>> f15f4eb0a0f0f4806084f7a6547a16ab74d7dd94
=======
>>>>>>> f15f4eb0a0f0f4806084f7a6547a16ab74d7dd94

st.title('Movie Recommender System')

selected_movie = st.selectbox(
<<<<<<< HEAD
<<<<<<< HEAD
    'Select a movie to get recommendations',
    movies['title'].values
)

if st.button('Recommend'):
    recommendations = recommend(selected_movie)
    st.write("### Recommended Movies:")
    for name in recommendations:
        st.info(name)
=======
=======
>>>>>>> f15f4eb0a0f0f4806084f7a6547a16ab74d7dd94
    'Select an option',movies['title'].values)

if st.button('Recommend'):
    recommendations = recommend(selected_movie)
    for i in recommendations:
<<<<<<< HEAD
     st.write(i)
>>>>>>> f15f4eb0a0f0f4806084f7a6547a16ab74d7dd94
=======
     st.write(i)
>>>>>>> f15f4eb0a0f0f4806084f7a6547a16ab74d7dd94
