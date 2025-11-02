package com.example.fashionai.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class OllamaRequest {
    
    private String model;
    private String prompt;
    private List<String> images;
    private boolean stream;
    
    @JsonProperty("temperature")
    private Double temperature;
}

