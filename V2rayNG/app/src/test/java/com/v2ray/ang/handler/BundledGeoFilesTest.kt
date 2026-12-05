package com.v2ray.ang.handler

import java.io.File
import java.io.IOException
import java.io.InputStream
import java.nio.file.Path
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertFalse
import org.junit.jupiter.api.Assertions.assertThrows
import org.junit.jupiter.api.Assertions.assertTrue
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.io.TempDir

class BundledGeoFilesTest {
    @TempDir
    lateinit var dir: Path

    @Test
    fun `the core cannot see a partially copied database`() {
        val target = File(dir.toFile(), "geosite.dat")
        val input = object : InputStream() {
            private var next = 0

            override fun read(): Int {
                assertFalse(target.exists())
                return if (next++ == 0) 7 else -1
            }
        }

        assertTrue(SettingsManager.installBundledGeoFile(target) { input })
        assertEquals(listOf<Byte>(7), target.readBytes().toList())
        assertTrue(dir.toFile().listFiles().orEmpty().none { it.extension == "tmp" })
    }

    @Test
    fun `an existing custom database is kept when the bundled copy finishes`() {
        val target = File(dir.toFile(), "geoip.dat")

        assertFalse(SettingsManager.installBundledGeoFile(target) {
            SettingsManager.installAssetFile(target, replaceExisting = true) { "custom".byteInputStream() }
            "bundled".byteInputStream()
        })
        assertEquals("custom", target.readText())
        assertFalse(SettingsManager.installBundledGeoFile(target) { error("Existing database should be kept") })
        assertTrue(dir.toFile().listFiles().orEmpty().none { it.extension == "tmp" })
    }

    @Test
    fun `a failed copy leaves the asset fallback available`() {
        val target = File(dir.toFile(), "geosite.dat")
        val input = object : InputStream() {
            private var started = false

            override fun read(): Int {
                if (started) throw IOException("Read failed")
                started = true
                return 7
            }
        }

        assertThrows(IOException::class.java) { SettingsManager.installBundledGeoFile(target) { input } }
        assertFalse(target.exists())
        assertTrue(dir.toFile().list().orEmpty().isEmpty())
    }
}
