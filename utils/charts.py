import matplotlib.pyplot as plt

def create_bar_chart(df, column):
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(range(len(df)), df[column])

    ax.set_title(f"{column} Bar Chart")
    ax.set_xlabel("Records")
    ax.set_ylabel(column)

    return fig


def create_line_chart(df, column):
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(df[column])

    ax.set_title(f"{column} Line Chart")
    ax.set_xlabel("Records")
    ax.set_ylabel(column)

    return fig
