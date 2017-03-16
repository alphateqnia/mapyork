

def assign_borough(model_instance, borough_instance):
    """
    Assign a Borough instance (borough_instance) to the given scout model_instance
    """
    model_instance.borough = borough_instance
    model_instance.save()
    return model_instance
