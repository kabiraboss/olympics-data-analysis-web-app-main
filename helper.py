import numpy as np
import pandas as pd


def fetch_medal_tally(df, year, country):

    medal_df = df.drop_duplicates(
        subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal']
    )

    if year == 'Overall' and country == 'Overall':
        temp_df = medal_df

    elif year == 'Overall' and country != 'Overall':
        temp_df = medal_df[medal_df['region'] == country]

    elif year != 'Overall' and country == 'Overall':
        temp_df = medal_df[medal_df['Year'] == int(year)]

    else:
        temp_df = medal_df[
            (medal_df['Year'] == int(year)) &
            (medal_df['region'] == country)
        ]

    if year == 'Overall' and country != 'Overall':
        x = (
            temp_df.groupby('Year')[['Gold', 'Silver', 'Bronze']]
            .sum()
            .reset_index()
            .sort_values('Year')
        )
    else:
        x = (
            temp_df.groupby('region')[['Gold', 'Silver', 'Bronze']]
            .sum()
            .reset_index()
            .sort_values('Gold', ascending=False)
        )

    x['total'] = x['Gold'] + x['Silver'] + x['Bronze']

    return x.astype({'Gold': int, 'Silver': int, 'Bronze': int, 'total': int})



def country_year_list(df):

    years = sorted(df['Year'].unique().tolist())
    years.insert(0, 'Overall')

    country = sorted(df['region'].dropna().unique().tolist())
    country.insert(0, 'Overall')

    return years, country



def data_over_time(df, col):
    """
    FIXED: No value_counts(), no 'index', Pandas-safe
    """

    temp_df = df.drop_duplicates(['Year', col])

    temp_df = (
        temp_df.groupby('Year')[col]
        .count()
        .reset_index()
        .sort_values('Year')
    )

    temp_df.rename(columns={'Year': 'Edition'}, inplace=True)
    return temp_df


def most_successful(df, sport):

    temp_df = df.dropna(subset=['Medal'])

    if sport != 'Overall':
        temp_df = temp_df[temp_df['Sport'] == sport]

    x = (
        temp_df.groupby('Name')
        .size()
        .reset_index(name='Medals')
        .sort_values('Medals', ascending=False)
        .head(15)
        .merge(df[['Name', 'Sport', 'region']], on='Name', how='left')
        .drop_duplicates('Name')
    )

    return x



def yearwise_medal_tally(df, country):

    temp_df = df.dropna(subset=['Medal']).drop_duplicates(
        subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal']
    )

    new_df = temp_df[temp_df['region'] == country]

    return new_df.groupby('Year').count()['Medal'].reset_index()


def country_event_heatmap(df, country):

    temp_df = df.dropna(subset=['Medal']).drop_duplicates(
        subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal']
    )

    new_df = temp_df[temp_df['region'] == country]

    return new_df.pivot_table(
        index='Sport',
        columns='Year',
        values='Medal',
        aggfunc='count'
    ).fillna(0)



def most_successful_countrywise(df, country):

    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df[temp_df['region'] == country]

    x = (
        temp_df.groupby('Name')
        .size()
        .reset_index(name='Medals')
        .sort_values('Medals', ascending=False)
        .head(10)
        .merge(df[['Name', 'Sport']], on='Name', how='left')
        .drop_duplicates('Name')
    )

    return x


