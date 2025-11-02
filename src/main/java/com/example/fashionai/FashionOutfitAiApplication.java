package com.example.fashionai;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.ConfigurationPropertiesScan;

@SpringBootApplication
@ConfigurationPropertiesScan
public class FashionOutfitAiApplication {

    public static void main(String[] args) {
        SpringApplication.run(FashionOutfitAiApplication.class, args);
    }
}

