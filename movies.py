import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 3 types - Simple, Content-based and Collaborative
# Simple --> take out ratings


# Weighted Rating - 

# (v/v+m)*R + (m/v+m)*C

# v is the number of votes (vote_count)
# m is the minimum votes required to be listed in chart
# R is the average rating for the movie (vote_average)
# C is the mean vote across the whole report

data = pd.read_csv('movies_metadata.csv')
print(data.head())
print(data.info())

# calculate c and m 

C = data['vote_average'].mean()
m = data['vote_count'].quantile(0.90)

q_movies = data.copy().loc[data['vote_count']>=m]

def WR(x,m=m, C=C):
    v = x['vote_count']
    R = x['vote_average']
    return (v/v+m)*R + (m/v+m)*C

q_movies['scores'] = q_movies.apply(WR, axis = 1)

# sorting

q_movies = q_movies.sort_values('scores', ascending = False)
print(q_movies.head())

print(q_movies[['title', 'vote_count', 'vote_average', 'scores']].head(10))