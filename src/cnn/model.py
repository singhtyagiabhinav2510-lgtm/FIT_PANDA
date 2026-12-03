import torch
import torch.nn as nn
from torchvision import models


def create_model(num_classes, pretrained=True):

    # Load pretrained ResNet50
    if pretrained:
        weights = models.ResNet50_Weights.DEFAULT
    else:
        weights = None

    model = models.resnet50(weights=weights)

    # Freeze the pretrained layers
    for param in model.parameters():
        param.requires_grad = False

    # Replace the final classification layer
    input_features = model.fc.in_features

    model.fc = nn.Linear(
        input_features,
        num_classes
    )

    return model
