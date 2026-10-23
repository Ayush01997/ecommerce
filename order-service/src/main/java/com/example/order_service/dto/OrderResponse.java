package com.example.order_service.dto;


public record OrderResponse( Long orderId,
        String productId,
        Integer quantity,
        String status) {

}
