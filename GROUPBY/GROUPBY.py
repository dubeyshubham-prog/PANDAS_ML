#REQUIRED LIBRARIES & DATASET IS AVAILABLE HERE =====================>
#REQUIRED LIBRARIES ------------------->
import numpy as np
import pandas as pd
#REQUIRED DATASET --------------------->
#MOVIES
movies = pd.read_csv("imdb-top-1000.csv")
print(movies.columns)
#====================================================================>


#APPLYING BASIC AGGREGATION FUNCTION ON GROUP-BY OBJECT =============>
genres = movies.groupby('Genre')
#BASIC FUNCTIONS
# print(genres.std(numeric_only=True))#CALCULATES STANDARD DEVIATION

#FIND THE TOP 3 GENRES BY TOTAL EARNING
top_3 = movies.groupby('Genre')['Gross'].sum().sort_values(ascending=False)
# print(top_3.head(3))

#FIND THE GENRE WITH THE HIGHEST IMDB RATING
top_1 = movies.groupby('Genre')['IMDB_Rating'].mean().sort_values(ascending=False)
# print(top_1.head(1))

#FIND NUMBER OF MOVIES DONE BY EACH ACTOR
actor = movies.groupby('Star1')['Series_Title'].count().sort_values(ascending=False)
# print(actor)
#====================================================================>


#GROUPBY DIFFERENT TYPES OF ATTRIBUTE AND METHODS ===================>
#ATTRIBUTES --------------------------->
'''print(len(movies.groupby('Genre')))#TELLS YOU NO OF GENRES
print(movies['Genre'].nunique())#TELLS YOU NO OF UNIQUE GENRE
print(movies.groupby('Genre').size())#NO OF VALUES IN EACH GENRE'''

genre = movies.groupby('Genre')
# print(genre.nth(2))
'''print(genre.get_group('Fantasy'))#ONLY FANTASY MOVIES
print(movies[movies['Genre']=='Fantasy'])
print(genre.groups)#LIST OF CONTENT IN EVERY GENRES
print(genre.describe())
genres.sample(2,replace=True)
print(genre.nunique())'''

#AGGREGRATION METHOD ------------------->
#PASSING DICT
genre = genre.agg(
        {
            'Runtime':'mean',
            'IMDB_Rating':'mean',
            'No_of_Votes':'sum',
            'Gross':'sum',
            'Metascore':'min'
        }
    )
# print(genre)

#PASSING LIST
genre = genre.agg(['min',
                   'max',
                   'sum',
                   'mean'])
# print(genre)

#ADDING BOTH THE SYNTAX
genre = genre.agg({
    'Runtime':['min','max'],
    'IMDB_Rating':['mean','sum'],
    'No_of_Votes':['min','sum']
})
# print(genre)
#====================================================================>


