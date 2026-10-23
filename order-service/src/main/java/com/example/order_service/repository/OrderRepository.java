package com.example.order_service.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import com.example.order_service.entity.OrderEntity;


public interface OrderRepository extends JpaRepository<OrderEntity, Long> {

}
