import React, { useState, useRef } from 'react';
import { View, Text, StyleSheet, TouchableOpacity, Alert, Image } from 'react-native';
import { CameraView } from 'expo-camera';
import { useRouter, useLocalSearchParams } from 'expo-router';
import { SafeAreaView } from 'react-native-safe-area-context';
import { api } from '../api';
import { Ionicons } from '@expo/vector-icons';

export default function CameraScreen() {
  const router = useRouter();
  const params = useLocalSearchParams();
  const sessionId = params.sessionId as string;
  
  const [photoUri, setPhotoUri] = useState<string | null>(null);
  const [photoBase64, setPhotoBase64] = useState<string | null>(null);
  const [isSaving, setIsSaving] = useState(false);
  const cameraRef = useRef<any>(null);

  const takePicture = async () => {
    if (!cameraRef.current) return;

    try {
      const photo = await cameraRef.current.takePictureAsync({
        quality: 0.7,
        base64: true,
      });
      setPhotoUri(photo.uri);
      setPhotoBase64(photo.base64);
      console.log('Photo taken, base64 length:', photo.base64?.length);
    } catch (error) {
      console.error('Error taking photo:', error);
      Alert.alert('Klaida', 'Nepavyko nufotografuoti.');
    }
  };

  const savePhoto = async () => {
    if (!photoBase64 || !sessionId) {
      Alert.alert('Klaida', 'Nuotrauka nepasiruošusi arba sesijos ID nerastas.');
      return;
    }

    try {
      setIsSaving(true);
      
      console.log('Saving photo, session_id:', sessionId, 'base64 length:', photoBase64.length);
      
      const response = await api.post('/api/session/photo', {
        session_id: sessionId,
        photo_base64: photoBase64,
      });

      console.log('Photo saved successfully:', response.data);
      Alert.alert('Sėkmė', 'Nuotrauka išsaugota!');
      router.back();
    } catch (error: any) {
      console.error('Error saving photo:', error);
      const errorMessage = error.response?.data?.detail || 'Nepavyko išsaugoti nuotraukos.';
      Alert.alert('Klaida', errorMessage);
    } finally {
      setIsSaving(false);
    }
  };

  const retake = () => {
    setPhotoUri(null);
    setPhotoBase64(null);
  };

  if (photoUri) {
    return (
      <SafeAreaView style={styles.container}>
        <Image source={{ uri: photoUri }} style={styles.preview} />
        <View style={styles.buttonContainer}>
          <TouchableOpacity 
            style={styles.ovalButton} 
            onPress={retake} 
            disabled={isSaving}
          >
            <Ionicons name="refresh" size={28} color="white" />
            <Text style={styles.buttonText}>Iš naujo</Text>
          </TouchableOpacity>
          <TouchableOpacity 
            style={[styles.ovalButton, styles.saveButton]} 
            onPress={savePhoto}
            disabled={isSaving}
          >
            <Ionicons name="checkmark" size={28} color="white" />
            <Text style={styles.buttonText}>
              {isSaving ? 'Saugoma...' : 'Išsaugoti'}
            </Text>
          </TouchableOpacity>
        </View>
      </SafeAreaView>
    );
  }

  return (
    <SafeAreaView style={styles.container}>
      <CameraView
        style={styles.camera}
        ref={cameraRef}
        facing="back"
      >
        <View style={styles.cameraControls}>
          <TouchableOpacity style={styles.captureButton} onPress={takePicture}>
            <View style={styles.captureButtonInner} />
          </TouchableOpacity>
        </View>
      </CameraView>
      <TouchableOpacity style={styles.backButton} onPress={() => router.back()}>
        <Ionicons name="arrow-back" size={24} color="white" />
      </TouchableOpacity>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: 'black',
  },
  camera: {
    flex: 1,
  },
  cameraControls: {
    flex: 1,
    backgroundColor: 'transparent',
    flexDirection: 'row',
    justifyContent: 'center',
    alignItems: 'flex-end',
    paddingBottom: 40,
  },
  captureButton: {
    width: 70,
    height: 70,
    borderRadius: 35,
    backgroundColor: 'rgba(255, 255, 255, 0.3)',
    justifyContent: 'center',
    alignItems: 'center',
  },
  captureButtonInner: {
    width: 60,
    height: 60,
    borderRadius: 30,
    backgroundColor: 'white',
  },
  backButton: {
    position: 'absolute',
    top: 60,
    left: 20,
    width: 40,
    height: 40,
    borderRadius: 20,
    backgroundColor: 'rgba(0, 0, 0, 0.5)',
    justifyContent: 'center',
    alignItems: 'center',
  },
  preview: {
    flex: 1,
  },
  buttonContainer: {
    flexDirection: 'row',
    justifyContent: 'center',
    gap: 16,
    paddingVertical: 24,
    paddingHorizontal: 20,
    backgroundColor: 'black',
  },
  ovalButton: {
    flexDirection: 'column',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#374151',
    paddingVertical: 16,
    paddingHorizontal: 32,
    borderRadius: 50,
    minWidth: 120,
    gap: 6,
  },
  saveButton: {
    backgroundColor: '#22c55e',
  },
  buttonText: {
    color: 'white',
    fontSize: 14,
    fontWeight: '600',
  },
});