package com.example.fashionai.controller;

import com.example.fashionai.dto.OutfitRecommendationResponse;
import com.example.fashionai.service.OutfitRecommendationService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

@Slf4j
@RestController
@RequestMapping("/api/outfit")
@RequiredArgsConstructor
public class OutfitController {

    private final OutfitRecommendationService outfitRecommendationService;

    @PostMapping(value = "/recommend", consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    public ResponseEntity<OutfitRecommendationResponse> recommendOutfit(
            @RequestParam("images") MultipartFile[] images) {
        
        try {
            log.info("Received outfit recommendation request with {} images", images.length);
            
            // Validate input
            if (images == null || images.length == 0) {
                return ResponseEntity.badRequest()
                        .body(OutfitRecommendationResponse.builder()
                                .success(false)
                                .error("En az bir resim yüklemelisiniz")
                                .build());
            }
            
            if (images.length > 10) {
                return ResponseEntity.badRequest()
                        .body(OutfitRecommendationResponse.builder()
                                .success(false)
                                .error("Maksimum 10 resim yükleyebilirsiniz")
                                .build());
            }
            
            // Validate file types
            for (MultipartFile image : images) {
                if (!isValidImageFile(image)) {
                    return ResponseEntity.badRequest()
                            .body(OutfitRecommendationResponse.builder()
                                    .success(false)
                                    .error("Sadece resim dosyaları (JPG, PNG, JPEG) yükleyebilirsiniz")
                                    .build());
                }
            }
            
            OutfitRecommendationResponse response = outfitRecommendationService.recommendOutfit(images);
            
            if (response.isSuccess()) {
                return ResponseEntity.ok(response);
            } else {
                return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(response);
            }
            
        } catch (Exception e) {
            log.error("Error processing outfit recommendation", e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(OutfitRecommendationResponse.builder()
                            .success(false)
                            .error("İşlem sırasında bir hata oluştu: " + e.getMessage())
                            .build());
        }
    }
    
    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("Outfit Recommendation Service is running!");
    }
    
    private boolean isValidImageFile(MultipartFile file) {
        if (file.isEmpty()) {
            return false;
        }
        
        String contentType = file.getContentType();
        return contentType != null && (
                contentType.equals("image/jpeg") ||
                contentType.equals("image/jpg") ||
                contentType.equals("image/png")
        );
    }
}

