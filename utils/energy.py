def energy_impact(user):

    return f"+{min(20, user['hunger']*3 + user['energy_level']*2)}%"
