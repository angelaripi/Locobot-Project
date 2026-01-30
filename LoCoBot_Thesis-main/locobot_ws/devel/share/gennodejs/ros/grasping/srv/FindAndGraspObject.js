// Auto-generated. Do not edit!

// (in-package grasping.srv)


"use strict";

const _serializer = _ros_msg_utils.Serialize;
const _arraySerializer = _serializer.Array;
const _deserializer = _ros_msg_utils.Deserialize;
const _arrayDeserializer = _deserializer.Array;
const _finder = _ros_msg_utils.Find;
const _getByteLength = _ros_msg_utils.getByteLength;

//-----------------------------------------------------------


//-----------------------------------------------------------

class FindAndGraspObjectRequest {
  constructor(initObj={}) {
    if (initObj === null) {
      // initObj === null is a special case for deserialization where we don't initialize fields
      this.target_object_class = null;
    }
    else {
      if (initObj.hasOwnProperty('target_object_class')) {
        this.target_object_class = initObj.target_object_class
      }
      else {
        this.target_object_class = 0;
      }
    }
  }

  static serialize(obj, buffer, bufferOffset) {
    // Serializes a message object of type FindAndGraspObjectRequest
    // Serialize message field [target_object_class]
    bufferOffset = _serializer.int32(obj.target_object_class, buffer, bufferOffset);
    return bufferOffset;
  }

  static deserialize(buffer, bufferOffset=[0]) {
    //deserializes a message object of type FindAndGraspObjectRequest
    let len;
    let data = new FindAndGraspObjectRequest(null);
    // Deserialize message field [target_object_class]
    data.target_object_class = _deserializer.int32(buffer, bufferOffset);
    return data;
  }

  static getMessageSize(object) {
    return 4;
  }

  static datatype() {
    // Returns string type for a service object
    return 'grasping/FindAndGraspObjectRequest';
  }

  static md5sum() {
    //Returns md5sum for a message object
    return 'e9f45dc9461adfbd855bd975aaa36e8d';
  }

  static messageDefinition() {
    // Returns full string definition for message
    return `
    int32 target_object_class
    
    `;
  }

  static Resolve(msg) {
    // deep-construct a valid message object instance of whatever was passed in
    if (typeof msg !== 'object' || msg === null) {
      msg = {};
    }
    const resolved = new FindAndGraspObjectRequest(null);
    if (msg.target_object_class !== undefined) {
      resolved.target_object_class = msg.target_object_class;
    }
    else {
      resolved.target_object_class = 0
    }

    return resolved;
    }
};

class FindAndGraspObjectResponse {
  constructor(initObj={}) {
    if (initObj === null) {
      // initObj === null is a special case for deserialization where we don't initialize fields
      this.success = null;
    }
    else {
      if (initObj.hasOwnProperty('success')) {
        this.success = initObj.success
      }
      else {
        this.success = false;
      }
    }
  }

  static serialize(obj, buffer, bufferOffset) {
    // Serializes a message object of type FindAndGraspObjectResponse
    // Serialize message field [success]
    bufferOffset = _serializer.bool(obj.success, buffer, bufferOffset);
    return bufferOffset;
  }

  static deserialize(buffer, bufferOffset=[0]) {
    //deserializes a message object of type FindAndGraspObjectResponse
    let len;
    let data = new FindAndGraspObjectResponse(null);
    // Deserialize message field [success]
    data.success = _deserializer.bool(buffer, bufferOffset);
    return data;
  }

  static getMessageSize(object) {
    return 1;
  }

  static datatype() {
    // Returns string type for a service object
    return 'grasping/FindAndGraspObjectResponse';
  }

  static md5sum() {
    //Returns md5sum for a message object
    return '358e233cde0c8a8bcfea4ce193f8fc15';
  }

  static messageDefinition() {
    // Returns full string definition for message
    return `
    bool success
    
    
    `;
  }

  static Resolve(msg) {
    // deep-construct a valid message object instance of whatever was passed in
    if (typeof msg !== 'object' || msg === null) {
      msg = {};
    }
    const resolved = new FindAndGraspObjectResponse(null);
    if (msg.success !== undefined) {
      resolved.success = msg.success;
    }
    else {
      resolved.success = false
    }

    return resolved;
    }
};

module.exports = {
  Request: FindAndGraspObjectRequest,
  Response: FindAndGraspObjectResponse,
  md5sum() { return '9a0702941a717c0bb503e2c20e9f30e0'; },
  datatype() { return 'grasping/FindAndGraspObject'; }
};
