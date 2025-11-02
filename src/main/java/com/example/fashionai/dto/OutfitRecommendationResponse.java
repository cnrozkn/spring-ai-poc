package com.example.fashionai.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class OutfitRecommendationResponse {
    
    private String recommendation;
    private List<String> selectedItems;
    private String reasoning;
    private boolean success;
    private String error;
}

